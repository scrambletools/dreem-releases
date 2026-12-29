#!/usr/bin/env bash
# Builds dreem.run into OUT in every language, from site/ and the latest release, or RELEASE_TAG's: scripts/build-site.sh [OUT]
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
out=${1:-$root/build/site}
repository=scrambletools/dreem-releases

rm -rf "$out"
mkdir -p "$out"
cp -r "$root"/site/. "$out/"
rm -rf "$out/i18n"

if [ -n "${RELEASE_TAG:-}" ]; then
    pick="map(select(.tag_name == \"$RELEASE_TAG\"))[0] // empty"
else
    pick='map(select(.draft or .prerelease | not))[0] // empty'
fi
release=$(mktemp)
trap 'rm -f "$release"' EXIT
gh api "repos/$repository/releases" --jq "$pick" >"$release"

if [ -s "$release" ]; then
    uv run "$root/scripts/site.py" build "$out" "$release"
elif [ -n "${RELEASE_TAG:-}" ]; then
    echo "no release $RELEASE_TAG in $repository" >&2
    exit 1
else
    uv run "$root/scripts/site.py" build "$out"
fi

# The Microsoft Store takes a package only from an address that gives the file itself, which a
# release's does not: it sends on to another. So the latest releases' MSIs are on dreem.run too,
# at an address of their own that never holds another file.
gh api "repos/$repository/releases" \
    --jq 'map(select(.draft or .prerelease | not))[:5][] | .tag_name as $tag | .assets[] | select(.name | endswith(".msi")) | "\($tag) \(.name) \(.digest // "") \(.browser_download_url)"' |
    while read -r tag name digest url; do
        folder="$out/downloads/${tag#v}"
        mkdir -p "$folder"
        curl -sSLf --retry 3 -o "$folder/$name" "$url"
        echo "${digest#sha256:}  $folder/$name" | sha256sum --check --quiet
    done
echo "Built dreem.run in $out"
