#!/usr/bin/env python3
"""Bring a release's MSI to the Microsoft Store as an update of dreem.

  microsoft_store.py look|prepare|publish VERSION MSI_URL NOTES_FILE

look only reads: it signs in, and says what the Store has now and what would be sent. prepare
puts the MSI and what's new in the Store's draft, which nobody else sees, and stops. publish
also submits the draft. The Store publishes a submission by itself once it passes
certification, so publish needs the owner's approval each time.

It uses Microsoft's submission API for MSI and EXE apps, which updates an app whose first
submission was made in Partner Center.

Environment: MSSTORE_TENANT_ID, MSSTORE_CLIENT_ID, MSSTORE_CLIENT_SECRET, MSSTORE_SELLER_ID
and MSSTORE_PRODUCT_ID.
"""

import json
import os
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

from common import Refused, call, short_notes, stop

LOGIN = os.environ.get("MSSTORE_LOGIN_URL", "https://login.microsoftonline.com")
STORE = os.environ.get("MSSTORE_API_URL", "https://api.store.microsoft.com")
WAIT = float(os.environ.get("MSSTORE_WAIT_SECONDS", "15"))
# How long the Store may take to fetch the MSI, or to finish what it was doing before.
PATIENCE = 60 * 60
# The characters the Store takes under What's new in this version.
MOST_NOTES = 1500


class Store:
    def __init__(self):
        self.product = os.environ["MSSTORE_PRODUCT_ID"]
        self.sign_in()

    def sign_in(self):
        form = urllib.parse.urlencode(
            {
                "grant_type": "client_credentials",
                "client_id": os.environ["MSSTORE_CLIENT_ID"],
                "client_secret": os.environ["MSSTORE_CLIENT_SECRET"],
                "scope": "https://api.store.microsoft.com/.default",
            }
        ).encode()
        url = f"{LOGIN}/{os.environ['MSSTORE_TENANT_ID']}/oauth2/v2.0/token"
        with urllib.request.urlopen(urllib.request.Request(url, data=form), timeout=60) as answer:
            self.token = json.load(answer)["access_token"]

    def ask(self, method, path, body=None):
        """The whole answer, whether the Store agreed or not. A token lasts an hour."""
        for again in (True, False):
            try:
                return call(
                    method,
                    f"{STORE}/submission/v1/product/{self.product}/{path}",
                    {
                        "Authorization": f"Bearer {self.token}",
                        "X-Seller-Account-Id": os.environ["MSSTORE_SELLER_ID"],
                    },
                    body,
                )
            except Refused as refused:
                if refused.status != 401 or not again:
                    raise
                self.sign_in()

    def get(self, method, path, body=None):
        answer = self.ask(method, path, body)
        if not answer.get("isSuccess"):
            stop(f"the Store refused {method} {path}: {json.dumps(answer.get('errors'))}")
        return answer.get("responseData") or {}

    def ready(self):
        """Wait until every part of the draft is ready, the MSI fetched included."""
        end = time.monotonic() + PATIENCE
        while True:
            answer = self.ask("GET", "status")
            if (answer.get("responseData") or {}).get("isReady"):
                return
            errors = [
                error
                for error in answer.get("errors") or []
                if error.get("target") != "packages" or error.get("code") == "packageuploaderror"
            ]
            if errors:
                stop(f"the Store's draft has problems: {json.dumps(errors)}")
            if time.monotonic() > end:
                stop("the Store's draft was not ready within an hour")
            time.sleep(WAIT)


def main():
    if len(sys.argv) != 5 or sys.argv[1] not in ("look", "prepare", "publish"):
        sys.exit(__doc__)
    action, version, url, notes_file = sys.argv[1:]
    notes = short_notes(Path(notes_file).read_text(), version, MOST_NOTES)

    store = Store()
    current = store.get("GET", "packages").get("packages") or []
    languages = next((each["languages"] for each in current if each.get("languages")), ["en-us"])
    package = {
        "packageUrl": url,
        "languages": languages,
        "architectures": ["X64"],
        # The Store runs an MSI with /qn itself.
        "isSilentInstall": True,
        "packageType": "msi",
    }
    listings = store.get("GET", "metadata/listings").get("listings")
    listings = [listings] if isinstance(listings, dict) else listings or []
    print("In the Store:", ", ".join(each.get("packageUrl", "?") for each in current) or "no package")
    print("Listings:", ", ".join(each.get("language", "?") for each in listings) or "none")
    print("To send:", json.dumps(package))
    print(f"What's new ({len(notes)} characters):\n{notes}")
    if not listings:
        stop("the Store has no listing of dreem; make its first submission in Partner Center")
    if any(each.get("packageUrl") == url for each in current):
        print("The Store's draft already has this package.")
    if action == "look":
        print("Nothing was sent.")
        return

    store.ready()
    for listing in listings:
        # Only what is sent changes, but Microsoft requires these with any change to a listing.
        kept = ("language", "description", "additionalLicenseTerms")
        changed = {key: listing[key] for key in kept if listing.get(key) is not None}
        store.get("PATCH", "metadata", {"listings": {**changed, "whatsNew": notes}})
        store.ready()
    store.get("PUT", "packages", {"packages": [package]})
    store.get("POST", "packages/commit")
    store.ready()
    if action != "publish":
        print(f"The Store's draft of dreem {version} is ready. Publishing it waits for approval.")
        return
    submission = store.get("POST", "submit").get("submissionId")
    if not submission:
        stop("the Store gave no submission's id, so look at the app in Partner Center")
    state = store.get("GET", f"submission/{submission}/status")
    if state.get("hasFailed"):
        stop(f"submission {submission} failed: {json.dumps(state)}")
    print(f"Submitted dreem {version}: submission {submission}, {state.get('publishingStatus')}")
    print("The Store publishes it once it passes certification.")


main()
