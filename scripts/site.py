# /// script
# requires-python = ">=3.12"
# ///
"""dreem.run's pages in every language, with the download table filled in from a release.

The English pages in site/ are the source. Each block of text, such as a paragraph, heading,
list item, table cell or caption, and each alt, title, aria-label, data-play and data-pause,
is kept in site/i18n/en.json, keyed by a hash of the English. site/i18n/LANG.json holds each
language's translation of them. A tag with attributes stands as a short name such as
<a1>...</a1>, and a release number as {v}, so a translation holds only the words.

  site.py extract              writes site/i18n/en.json
  site.py check [LANG...]      lists what each language lacks or breaks
  site.py build OUT [RELEASE]  writes English at OUT and each language in OUT/LANG
"""

import hashlib
import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
CATALOGS = SITE / "i18n"
PAGES = ["index.html", "tour.html", "blender.html", "specs.html", "formats.html"]
ORIGIN = "https://dreem.run"
RIGHT_TO_LEFT = {"ar", "fa", "he", "ur"}
# These hold only what they spell differently, and take the rest from the English.
SPELLING_ONLY = {"en-GB"}

BLOCKS = {
    "title", "h1", "h2", "h3", "h4", "p", "li", "td", "th", "dt", "dd",
    "figcaption", "summary", "caption", "label", "button", "option",
}
INLINE = {"a", "span"}
VOID = {
    "area", "base", "br", "col", "embed", "hr", "img", "input", "link",
    "meta", "source", "track", "wbr", "path",
}
SKIP = {"script", "style", "pre"}
ATTRIBUTES = {"alt", "title", "aria-label", "placeholder", "data-play", "data-pause"}
VERSION = re.compile(r"(?<![\d.])\d+\.\d+\.\d+(?![\d.])")
# Text the build adds to translated pages, after the heading of the section it names.
EXTRAS = {
    "extra:licence-note": "This translation is given for convenience. The English version of "
    "this section is the one that applies.",
}
NOTES = {"extra:licence-note": ("index.html", "licence")}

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
    "riscv64": "RISC-V",
    "macos": "Apple silicon and Intel",
}
MARKERS = ("data-release", "data-version", "data-asset", "data-processors")


def key_of(text):
    return hashlib.sha1(text.encode()).hexdigest()[:12]


START_TAG = re.compile(r"<([a-zA-Z][a-zA-Z0-9]*)(\s[^<>]*?)?(/?)>|</([a-zA-Z][a-zA-Z0-9]*)>")


def template(source):
    """A block's text on one line with short tag names and {v}, and what puts them back."""
    tags = {}
    counts = {}
    open_names = []

    def shorten(match):
        name, attributes, void, closing = match.groups()
        if closing:
            for index in range(len(open_names) - 1, -1, -1):
                if open_names[index][0] == closing:
                    short = open_names.pop(index)[1]
                    return f"</{short}>" if short else match[0]
            return match[0]
        if not attributes or not attributes.strip():
            if name not in VOID and not void:
                open_names.append((name, None))
            return match[0]
        counts[name] = counts.get(name, 0) + 1
        short = f"{name}{counts[name]}"
        tags[short] = match[0]
        if name not in VOID and not void:
            open_names.append((name, short))
        return f"<{short}>"

    text = START_TAG.sub(shorten, " ".join(source.split()))
    numbers = VERSION.findall(text)
    return VERSION.sub("{v}", text), tags, numbers


def normalized(source):
    return template(source)[0]


def restored(translated, source):
    """A translation with the English block's tags and release numbers put back."""
    _, tags, numbers = template(source)
    numbers = iter(numbers)

    def put_back(match):
        closing, short = match[1], match[2]
        if short not in tags:
            return match[0]
        if closing:
            return f"</{re.match(r'[a-zA-Z]+', short)[0]}>"
        return tags[short]

    text = re.sub(r"<(/?)([a-zA-Z]+\d+)>", put_back, translated)
    return re.sub(r"\{v\}", lambda _: next(numbers, "{v}"), text)


def has_words(source):
    text = re.sub(r"<code>.*?</code>", " ", source, flags=re.S)
    text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    return re.search(r"[^\W\d_]", text) is not None


class Segments(HTMLParser):
    """A page's blocks and attributes by where they are in its source, and any text outside them."""

    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.source = source
        self.lines = [0]
        for line in source.splitlines(keepends=True):
            self.lines.append(self.lines[-1] + len(line))
        self.stack = []
        self.blocks = []
        self.attributes = []
        self.stray = []
        self.skipping = 0

    def position(self):
        line, column = self.getpos()
        return self.lines[line - 1] + column

    def in_block(self):
        return any(entry[2] for entry in self.stack)

    def handle_starttag(self, tag, attrs):
        start = self.position()
        text = self.get_starttag_text()
        self.attribute_spans(start, text, tag, attrs)
        if tag in VOID:
            return
        if tag in SKIP:
            self.skipping += 1
        block = tag in BLOCKS or (tag in INLINE and not self.in_block())
        if block:
            for entry in self.stack:
                if entry[2]:
                    entry[3] = True
        self.stack.append([tag, start + len(text), block, False])

    def handle_startendtag(self, tag, attrs):
        self.attribute_spans(self.position(), self.get_starttag_text(), tag, attrs)

    def attribute_spans(self, start, text, tag, attrs):
        names = set(ATTRIBUTES)
        if tag == "meta" and dict(attrs).get("name") == "description":
            names.add("content")
        for name, value in attrs:
            if name not in names or not value or not has_words(value):
                continue
            found = re.search(r'\s%s\s*=\s*"([^"]*)"' % re.escape(name), text)
            if found:
                self.attributes.append((start + found.start(1), start + found.end(1), found[1]))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        end = self.position()
        while self.stack:
            open_tag, inner, block, holds = self.stack.pop()
            if open_tag in SKIP:
                self.skipping -= 1
            if block and not holds and open_tag == tag:
                content = self.source[inner:end]
                if has_words(content):
                    self.blocks.append((inner, end, content))
            if open_tag == tag:
                return

    def handle_data(self, data):
        if self.skipping or self.in_block() or not data.strip():
            return
        if has_words(data):
            self.stray.append(" ".join(data.split()))


def segments(page):
    source = (SITE / page).read_text()
    parser = Segments(source)
    parser.feed(source)
    parser.close()
    return source, parser


def catalog():
    """Every text of every page, in order, keyed by its hash."""
    texts = {}
    for page in PAGES:
        _, found = segments(page)
        if found.stray:
            sys.exit(f"{page}: text outside any block: {found.stray[:3]}")
        for _, _, content in found.blocks:
            text = normalized(content)
            texts.setdefault(key_of(text), {"page": page, "text": text})
        for _, _, value in found.attributes:
            text = normalized(value)
            texts.setdefault(key_of(text), {"page": page, "text": text, "attribute": True})
    for key, text in EXTRAS.items():
        texts[key] = {"page": NOTES[key][0], "text": text}
    return texts


def languages():
    return json.loads((CATALOGS / "languages.json").read_text())


def translations(language):
    path = CATALOGS / f"{language}.json"
    return json.loads(path.read_text()) if path.is_file() else {}


TAG = re.compile(r"</?([a-zA-Z][a-zA-Z0-9]*)")


def problems(language, source_texts):
    """Texts LANG lacks, texts the English no longer has, and markup, {v} or code that differs."""
    found = translations(language)
    said = []
    for key, entry in source_texts.items():
        if key not in found:
            if language not in SPELLING_ONLY:
                said.append(f"missing {key}: {entry['text'][:60]}")
            continue
        translated = found[key]
        if sorted(TAG.findall(translated)) != sorted(TAG.findall(entry["text"])):
            said.append(f"markup differs in {key}: {translated[:60]}")
        if translated.count("{v}") != entry["text"].count("{v}"):
            said.append(f"{{v}} differs in {key}")
        for code in re.findall(r"<code>(.*?)</code>", entry["text"]):
            if f"<code>{code}</code>" not in translated:
                said.append(f"<code>{code}</code> changed in {key}")
        if re.search("[–—]", translated):
            said.append(f"a dash in {key}")
    for key in found:
        if key not in source_texts:
            said.append(f"no longer in the English: {key}")
    return said


def asset(url):
    """Whether a relative URL is a file beside the pages, which a page one folder down reaches with ../."""
    if re.match(r"^([a-z]+:|#|/)", url):
        return False
    path = url.split("#")[0]
    return path not in ("", "./") and not path.endswith(".html")


def page_url(language, page, relative_from=None):
    folder = "" if language == "en" else f"{language}/"
    name = "" if page == "index.html" else page
    if relative_from is None:
        return f"{ORIGIN}/{folder}{name}"
    up = "" if relative_from == "en" else "../"
    return f"{up}{folder}{name}" or "./"


GLOBE = (
    '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">'
    '<path fill="currentColor" d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm6.9 6h-2.9a15.7 '
    "15.7 0 0 0-1.4-3.6A8 8 0 0 1 18.9 8ZM12 4c.8 1.2 1.5 2.5 1.9 4h-3.8c.4-1.5 1.1-2.8 "
    "1.9-4ZM4.3 14a8.2 8.2 0 0 1 0-4h3.4a16.5 16.5 0 0 0 0 4H4.3Zm.8 2h3a15.7 15.7 0 0 0 1.3 "
    "3.6A8 8 0 0 1 5.1 16Zm3-8h-3a8 8 0 0 1 4.3-3.6A15.7 15.7 0 0 0 8.1 8ZM12 20c-.8-1.2-1.5-"
    "2.5-1.9-4h3.8c-.4 1.5-1.1 2.8-1.9 4Zm2.3-6H9.7a14.7 14.7 0 0 1 0-4h4.6a14.7 14.7 0 0 1 0 "
    "4Zm.3 5.6c.6-1.1 1-2.3 1.3-3.6h3a8 8 0 0 1-4.3 3.6Zm1.7-5.6a16.5 16.5 0 0 0 0-4h3.4a8.2 "
    '8.2 0 0 1 0 4h-3.4Z"/></svg>'
)


def language_menu(page, current, names):
    items = []
    for code, values in names.items():
        here = ' aria-current="page"' if code == current else ""
        items.append(
            f'<li><a href="{page_url(code, page, relative_from=current)}" hreflang="{code}" '
            f'lang="{code}"{here}>{html.escape(values["name"])}</a></li>'
        )
    return (
        f'<details class="languages"><summary aria-label="{html.escape(names[current]["label"])}">'
        f'{GLOBE}<span>{html.escape(names[current]["name"])}</span></summary>'
        f'<ul>{"".join(items)}</ul></details>'
        # Closes the menu on a click or Escape elsewhere.
        "<script>(function () { var menu = document.currentScript.previousElementSibling;"
        ' document.addEventListener("click", function (event) {'
        " if (!menu.contains(event.target)) menu.open = false; });"
        ' document.addEventListener("keydown", function (event) {'
        ' if (event.key === "Escape") menu.open = false; }); })();</script>'
    )


# A reader arriving from another site, whose browser prefers one of the languages, is taken to it.
REDIRECT = """<script>
(function () {
  var languages = %s;
  try {
    if (document.referrer && new URL(document.referrer).host === location.host) return;
  } catch (e) {}
  var wanted = navigator.languages || [navigator.language || ""];
  for (var i = 0; i < wanted.length; i++) {
    var tag = wanted[i].toLowerCase();
    var match = languages[tag] || languages[tag.split("-")[0]];
    if (!match && tag.split("-")[0] === "en") return;
    if (match) {
      location.replace(match + "/" + location.pathname.split("/").pop() + location.hash);
      return;
    }
  }
})();
</script>"""


def redirect_script(names):
    table = {}
    for code in names:
        if code == "en":
            continue
        table[code.lower()] = code
        base = code.split("-")[0].lower()
        if base != "en":
            table.setdefault(base, code)
    for region in ("au", "nz", "ie", "za", "in"):
        table[f"en-{region}"] = "en-GB"
    table["zh-hk"] = table["zh-mo"] = table["zh-hant"] = "zh-TW"
    table["zh-hans"] = "zh-CN"
    table["no"] = table["nn"] = "nb"
    return REDIRECT % json.dumps(table, sort_keys=True)


def translated_page(page, language, names):
    source, found = segments(page)
    texts = {} if language == "en" else translations(language)
    attribute_spans = {(start, end) for start, end, _ in found.attributes}
    replacements = []
    for start, end, content in found.blocks + found.attributes:
        translated = texts.get(key_of(normalized(content)))
        if translated is not None:
            replacement = restored(translated, content)
            if (start, end) in attribute_spans:
                replacement = html.escape(html.unescape(replacement), quote=True)
            replacements.append((start, end, replacement))
    out = source
    for start, end, replacement in sorted(replacements, reverse=True):
        out = out[:start] + replacement + out[end:]

    direction = ' dir="rtl"' if language in RIGHT_TO_LEFT else ""
    out = out.replace('<html lang="en">', f'<html lang="{language}"{direction}>', 1)
    if language != "en":
        out = re.sub(
            r'(\s(?:src|href|poster)=")([^"]+)"',
            lambda m: f'{m[1]}../{m[2]}"' if asset(m[2]) else m[0],
            out,
        )
        out = re.sub(
            r'(\ssrcset=")([^"]+)"',
            lambda m: m[1]
            + ", ".join(
                f"../{item}" if asset(item.split()[0]) else item
                for item in map(str.strip, m[2].split(","))
            )
            + '"',
            out,
        )
    alternates = "".join(
        f'<link rel="alternate" hreflang="{code}" href="{page_url(code, page)}">\n' for code in names
    )
    alternates += f'<link rel="alternate" hreflang="x-default" href="{page_url("en", page)}">\n'
    if language == "en":
        alternates += redirect_script(names) + "\n"
    out = out.replace("</head>", alternates + "</head>", 1)
    out = re.sub(
        r'(<header class="top">.*?)(\s*</nav>)',
        lambda m: m[1] + "\n    " + language_menu(page, language, names) + m[2],
        out,
        count=1,
        flags=re.S,
    )
    for key, (note_page, section) in NOTES.items():
        note = texts.get(key)
        if note and page == note_page:
            out = re.sub(
                rf'(<section id="{section}"[^>]*>\s*<h2>.*?</h2>)',
                lambda m: m[1] + f'\n    <p class="small">{note}</p>',
                out,
                count=1,
                flags=re.S,
            )
    return out


def keep_only(page, kept, dropped):
    page = re.sub(rf"[ \t]*<!-- {dropped} -->.*?<!-- /{dropped} -->\n?", "", page, flags=re.S)
    return re.sub(rf"[ \t]*<!-- /?{kept} -->\n?", "", page)


def filled(page, release):
    version = release["tag_name"].removeprefix("v")
    files = {asset["name"]: asset["browser_download_url"] for asset in release["assets"]}

    order = list(PROCESSORS.values())

    def packages(kind):
        """The address of each processor's file."""
        pattern = re.compile(RELEASE_FILES[kind].format(version=re.escape(version)))
        found = {
            PROCESSORS[match["arch"]]: files[name]
            for name in files
            if (match := pattern.fullmatch(name))
        }
        return dict(sorted(found.items(), key=lambda item: order.index(item[0])))

    def links(kind):
        return " · ".join(f'<a href="{url}">{name}</a>' for name, url in packages(kind).items())

    def processors(match):
        """The processors that every kind of file named has one for."""
        kinds = [packages(kind) for kind in match[1].split()]
        return " / ".join(name for name in kinds[0] if all(name in kind for kind in kinds))

    def row(match):
        kind, body = match[1], match[2]
        if kind == "arch":
            return f"<tr>{body}</tr>" if "PKGBUILD" in files else ""
        if kind not in RELEASE_FILES:
            sys.exit(f"no release files fill in a {kind} row")
        found = links(kind)
        return f"<tr>{body.replace('<span data-release-links></span>', found)}</tr>" if found else ""

    def asset_link(match):
        name = match[1]
        if name not in files:
            sys.exit(f"release {release['tag_name']} has no {name}")
        return f'href="{files[name]}"'

    page = re.sub(r'<tr data-release="([a-z]+)">(.*?)</tr>', row, page, flags=re.S)
    page = re.sub(r'href="[^"]*" data-asset="([^"]+)"', asset_link, page)
    page = re.sub(r'<span data-processors="([a-z ]+)">[^<]*</span>', processors, page)
    return re.sub(r"<span data-version>[^<]*</span>", version, page)


def build(out, release):
    names = languages()
    for language in names:
        folder = out if language == "en" else out / language
        folder.mkdir(parents=True, exist_ok=True)
        for name in PAGES:
            page = translated_page(name, language, names)
            if release:
                page = filled(keep_only(page, "released", "unreleased"), release)
            else:
                page = keep_only(page, "unreleased", "released")
                page = re.sub(r'<span data-processors="[a-z ]+">([^<]*)</span>', r"\1", page)
            if left := [marker for marker in MARKERS if marker in page]:
                sys.exit(f"{language}/{name} still has {', '.join(left)} after the build")
            (folder / name).write_text(page)
    print(f"Built {len(PAGES)} pages in {len(names)} languages")


def main(arguments):
    command = arguments[1] if len(arguments) > 1 else ""
    if command == "extract":
        texts = catalog()
        (CATALOGS / "en.json").write_text(json.dumps(texts, ensure_ascii=False, indent=1) + "\n")
        print(f"{len(texts)} texts in site/i18n/en.json")
    elif command == "check":
        texts = catalog()
        wanted = arguments[2:] or [code for code in languages() if code != "en"]
        failed = False
        for language in wanted:
            said = problems(language, texts)
            failed = failed or bool(said)
            print(f"{language}: {len(said)} problems" if said else f"{language}: ok")
            for line in said[:20]:
                print(f"  {line}")
        sys.exit(1 if failed else 0)
    elif command == "build" and len(arguments) in (3, 4):
        release = json.loads(Path(arguments[3]).read_text()) if len(arguments) == 4 else None
        build(Path(arguments[2]), release)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
