"""What the store scripts share: calls to a JSON API, and a release's notes as plain text."""

import json
import re
import sys
import time
import urllib.error
import urllib.request

RELEASE_PAGE = "https://github.com/scrambletools/dreem-releases/releases/tag/v{version}"


class Refused(Exception):
    """An API's refusal: its HTTP status, and what it said."""

    def __init__(self, status, answer):
        super().__init__(f"HTTP {status}: {json.dumps(answer)[:2000]}")
        self.status = status
        self.answer = answer


def call(method, url, headers, body=None):
    """Send `body` as JSON and return the JSON answer, trying again when the server is busy."""
    data = None if body is None else json.dumps(body).encode()
    headers = {"Content-Type": "application/json", **headers}
    for attempt in range(5):
        request = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(request, timeout=120) as answer:
                text = answer.read()
                return json.loads(text) if text.strip() else {}
        except urllib.error.HTTPError as error:
            text = error.read().decode(errors="replace")
            # A write that failed inside the server may have been done, so only a read is repeated then.
            busy = error.code == 429 or (error.code in (502, 503, 504) and method == "GET")
            if busy and attempt < 4:
                time.sleep(int(error.headers.get("Retry-After") or 15 * (attempt + 1)))
                continue
            try:
                answer = json.loads(text)
            except ValueError:
                answer = text
            raise Refused(error.code, answer) from None


def plain(markdown):
    """Markdown's words without its marks."""
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", markdown)
    return re.sub(r"[`*]", "", text).strip()


def short_notes(markdown, version, limit):
    """Release notes for a store that takes `limit` characters of plain text.

    Whole when they fit. Otherwise the first sentence of each entry, as many as fit, and
    where to read the rest.
    """
    lines = [line.strip() for line in markdown.splitlines() if line.strip()]
    whole = "\n".join(
        plain(line.lstrip("#").strip()) if line.startswith("#") else plain(re.sub(r"^[-*] ", "• ", line))
        for line in lines
    )
    if whole and len(whole) <= limit:
        return whole
    rest = "All changes: " + RELEASE_PAGE.format(version=version)
    kept = []
    room = limit - len(rest)
    for line in lines:
        if line.startswith("#"):
            continue
        entry = re.sub(r"^[-*] ", "", line)
        first = plain(re.split(r"(?<=[.!?])\s+(?=[A-Z`])", entry, maxsplit=1)[0])
        first = f"• {first}" if entry != line else first
        if len(first) + 1 > room:
            break
        kept.append(first)
        room -= len(first) + 1
    return "\n".join([*kept, rest])


def stop(message):
    sys.exit(f"::error::{message}")
