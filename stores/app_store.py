#!/usr/bin/env python3
"""Bring a release's Mac App Store build, which dreem's own repository uploaded, to Apple's review.

  app_store.py look|prepare VERSION NOTES_FILE

look only reads, and says what App Store Connect has. prepare makes the version, gives it the
newest build of that version and the release notes, and submits it for review with manual
release: once Apple approves it, it stays unpublished until the owner releases it in App Store
Connect. Nothing here releases it. The app's first version is submitted by hand, with its
screenshots and the questions Apple asks.

Environment: APP_STORE_API_KEY (an App Store Connect key's .p8 file, as text or in base64),
APP_STORE_API_KEY_ID and APPLE_API_ISSUER. The key needs the role App Manager.
"""

import base64
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.parse
from pathlib import Path

from common import call, short_notes, stop

API = os.environ.get("APP_STORE_API_URL", "https://api.appstoreconnect.apple.com")
WAIT = float(os.environ.get("APP_STORE_WAIT_SECONDS", "30"))
BUNDLE = "tools.scramble.dreem"
# How long Apple may take to process an upload.
PATIENCE = 60 * 60
# The characters Apple takes under What's New.
MOST_NOTES = 4000
EDITABLE = {
    "PREPARE_FOR_SUBMISSION",
    "READY_FOR_REVIEW",
    "DEVELOPER_REJECTED",
    "REJECTED",
    "METADATA_REJECTED",
    "INVALID_BINARY",
}
OUT = {"READY_FOR_DISTRIBUTION", "REPLACED_WITH_NEW_VERSION"}


def token():
    """A pass for the API, for ten minutes."""

    def part(data):
        return base64.urlsafe_b64encode(data).rstrip(b"=")

    now = int(time.time())
    header = {"alg": "ES256", "kid": os.environ["APP_STORE_API_KEY_ID"], "typ": "JWT"}
    claims = {"iss": os.environ["APPLE_API_ISSUER"], "iat": now, "exp": now + 600, "aud": "appstoreconnect-v1"}
    message = part(json.dumps(header).encode()) + b"." + part(json.dumps(claims).encode())
    with tempfile.NamedTemporaryFile() as key:
        text = os.environ["APP_STORE_API_KEY"].strip()
        key.write(text.encode() + b"\n" if "PRIVATE KEY" in text else base64.b64decode(text))
        key.flush()
        der = subprocess.run(
            ["openssl", "dgst", "-sha256", "-sign", key.name], input=message, capture_output=True, check=True
        ).stdout
    # Two integers in DER, which the token wants as 32 bytes each.
    numbers, at = b"", 2
    for _ in range(2):
        length = der[at + 1]
        numbers += int.from_bytes(der[at + 2 : at + 2 + length], "big").to_bytes(32, "big")
        at += 2 + length
    return (message + b"." + part(numbers)).decode()


def ask(method, path, body=None, **filters):
    query = "?" + urllib.parse.urlencode(filters) if filters else ""
    return call(method, f"{API}/v1/{path}{query}", {"Authorization": f"Bearer {token()}"}, body)


def item(kind, attributes=None, identity=None, **relations):
    """A request's body: one `kind`, with the things it relates to as name=(kind, id)."""
    data = {"type": kind}
    if identity:
        data["id"] = identity
    if attributes:
        data["attributes"] = attributes
    if relations:
        data["relationships"] = {
            name: {"data": {"type": other, "id": other_id}} for name, (other, other_id) in relations.items()
        }
    return {"data": data}


def newest_build(app, version, wait):
    """The newest build of `version`, once Apple has processed it."""
    end = time.monotonic() + PATIENCE
    while True:
        builds = ask(
            "GET",
            "builds",
            **{
                "filter[app]": app,
                "filter[preReleaseVersion.version]": version,
                "filter[preReleaseVersion.platform]": "MAC_OS",
                "sort": "-uploadedDate",
                "limit": 10,
            },
        )["data"]
        newest = builds[0] if builds else None
        state = newest["attributes"]["processingState"] if newest else "not uploaded"
        print(f"Build of {version}: {state}")
        if state == "VALID" or not wait:
            return newest if state == "VALID" else None
        if state in ("FAILED", "INVALID"):
            stop(f"Apple could not process the build of {version}: {state}")
        if time.monotonic() > end:
            stop(f"App Store Connect had no processed build of {version} within an hour")
        time.sleep(WAIT)


def main():
    if len(sys.argv) != 4 or sys.argv[1] not in ("look", "prepare", "publish"):
        sys.exit(__doc__)
    action, version, notes_file = sys.argv[1:]
    if action == "publish":
        print("A version Apple has approved is released by hand in App Store Connect, not from here.")
        return
    notes = short_notes(Path(notes_file).read_text(), version, MOST_NOTES)

    apps = ask("GET", "apps", **{"filter[bundleId]": BUNDLE})["data"]
    app = next((each["id"] for each in apps if each["attributes"]["bundleId"] == BUNDLE), None)
    if not app:
        stop(f"App Store Connect has no app {BUNDLE}, or the key cannot see it")
    versions = ask("GET", f"apps/{app}/appStoreVersions", **{"filter[platform]": "MAC_OS", "limit": 50})["data"]
    states = {each["attributes"]["versionString"]: each["attributes"]["appVersionState"] for each in versions}
    print("In App Store Connect:", ", ".join(f"{name} {state}" for name, state in states.items()) or "no version")
    if not OUT & set(states.values()):
        stop("no version of dreem is in the App Store yet; submit the first by hand in App Store Connect")
    if version in states and states[version] not in EDITABLE:
        print(f"{version} is already {states[version]}.")
        return
    build = newest_build(app, version, wait=action == "prepare")
    print(f"What's new ({len(notes)} characters):\n{notes}")
    if action == "look":
        print("Nothing was sent.")
        return
    if build["attributes"].get("usesNonExemptEncryption") is None:
        stop("the build does not say whether it uses encryption; answer it for the build in App Store Connect")

    # Apple keeps one version open at a time: an unfinished one becomes this one.
    draft = next((each for each in versions if each["attributes"]["appVersionState"] in EDITABLE), None)
    attributes = {"versionString": version, "releaseType": "MANUAL"}
    if draft:
        ask("PATCH", f"appStoreVersions/{draft['id']}", item("appStoreVersions", attributes, draft["id"]))
        draft = draft["id"]
    else:
        body = item("appStoreVersions", {"platform": "MAC_OS", **attributes}, app=("apps", app))
        draft = ask("POST", "appStoreVersions", body)["data"]["id"]
    ask(
        "PATCH",
        f"appStoreVersions/{draft}",
        item("appStoreVersions", identity=draft, build=("builds", build["id"])),
    )
    for text in ask("GET", f"appStoreVersions/{draft}/appStoreVersionLocalizations")["data"]:
        ask(
            "PATCH",
            f"appStoreVersionLocalizations/{text['id']}",
            item("appStoreVersionLocalizations", {"whatsNew": notes}, text["id"]),
        )

    reviews = ask("GET", f"apps/{app}/reviewSubmissions", **{"filter[platform]": "MAC_OS", "limit": 50})["data"]
    waiting = [each for each in reviews if each["attributes"]["state"] == "READY_FOR_REVIEW"]
    if waiting:
        review = waiting[0]["id"]
        held = ask("GET", f"reviewSubmissions/{review}/items", include="appStoreVersion")["data"]
        ours = [
            each
            for each in held
            if ((each.get("relationships", {}).get("appStoreVersion") or {}).get("data") or {}).get("id") == draft
        ]
        if len(ours) != len(held):
            stop("a submission with other things in it is open in App Store Connect; send or empty it first")
    else:
        body = item("reviewSubmissions", {"platform": "MAC_OS"}, app=("apps", app))
        review, ours = ask("POST", "reviewSubmissions", body)["data"]["id"], []
    if not ours:
        body = item(
            "reviewSubmissionItems",
            reviewSubmission=("reviewSubmissions", review),
            appStoreVersion=("appStoreVersions", draft),
        )
        ask("POST", "reviewSubmissionItems", body)
    ask("PATCH", f"reviewSubmissions/{review}", item("reviewSubmissions", {"submitted": True}, review))
    print(f"Submitted dreem {version} for review. Once approved, it waits to be released by hand.")


main()
