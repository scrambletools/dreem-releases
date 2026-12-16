# /// script
# requires-python = ">=3.12"
# ///
"""Writes dreem.run's pages into OUT, with the download table filled in from a release."""

import json
import re
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
PAGES = ["index.html", "tour.html", "blender.html", "specs.html", "formats.html"]
RELEASE_FILES = {
    "deb": r"dreem_{version}-1_(?P<arch>[^.]+)\.deb",
    "rpm": r"dreem-{version}-1\.(?P<arch>[^.]+)\.rpm",
    "tar": r"dreem-{version}-(?P<arch>[^-]+)-linux\.tar\.gz",
    "msi": r"dreem-{version}-(?P<arch>[^-.]+)\.msi",
    "zip": r"dreem-{version}-(?P<arch>[^-]+)-windows\.zip",
    "dmg": r"dreem-{version}-(?P<arch>macos)\.dmg",
}
PROCESSORS = {
    "amd64": "x86_64",
    "x86_64": "x86_64",
    "arm64": "ARM64",
    "aarch64": "ARM64",
    "macos": "Apple silicon and Intel",
}
MARKERS = ("data-release", "data-version", "data-asset")


def keep_only(page, kept, dropped):
    page = re.sub(rf"[ \t]*<!-- {dropped} -->.*?<!-- /{dropped} -->\n?", "", page, flags=re.S)
    return re.sub(rf"[ \t]*<!-- /?{kept} -->\n?", "", page)


def filled(page, release):
    version = release["tag_name"].removeprefix("v")
    files = {asset["name"]: asset["browser_download_url"] for asset in release["assets"]}

    def links(kind):
        pattern = re.compile(RELEASE_FILES[kind].format(version=re.escape(version)))
        found = sorted(
            (match["arch"], files[name]) for name in files if (match := pattern.fullmatch(name))
        )
        return " · ".join(f'<a href="{url}">{PROCESSORS.get(arch, arch)}</a>' for arch, url in found)

    def row(match):
        kind, body = match[1], match[2]
        if kind == "arch":
            return f"<tr>{body}</tr>" if "PKGBUILD" in files else ""
        if kind not in RELEASE_FILES:
            sys.exit(f"no release files fill in a {kind} row")
        found = links(kind)
        return f"<tr>{body.replace('<span data-release-links></span>', found)}</tr>" if found else ""

    def asset(match):
        name = match[1]
        if name not in files:
            sys.exit(f"release {release['tag_name']} has no {name}")
        return f'href="{files[name]}"'

    page = re.sub(r'<tr data-release="([a-z]+)">(.*?)</tr>', row, page, flags=re.S)
    page = re.sub(r'href="[^"]*" data-asset="([^"]+)"', asset, page)
    return re.sub(r"<span data-version>[^<]*</span>", version, page)


def main(arguments):
    if len(arguments) not in (2, 3):
        sys.exit("usage: site.py OUT [RELEASE.json]")
    out = Path(arguments[1])
    release = json.loads(Path(arguments[2]).read_text()) if len(arguments) == 3 else None
    for name in PAGES:
        page = (SITE / name).read_text()
        if release:
            page = filled(keep_only(page, "released", "unreleased"), release)
        else:
            page = keep_only(page, "unreleased", "released")
        if left := [marker for marker in MARKERS if marker in page]:
            sys.exit(f"{name} still has {', '.join(left)} after the build")
        (out / name).write_text(page)


if __name__ == "__main__":
    main(sys.argv)
