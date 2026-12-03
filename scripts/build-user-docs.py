"""Build only the reviewed user guides and local assets, never the docs tree."""

from __future__ import annotations

import argparse
import ipaddress
import re
import shutil
import tempfile
from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "quickstart.md": ("index.html", "Quickstart"),
    "user-guide.md": ("user-guide.html", "User Guide"),
    "privacy.md": ("privacy.html", "Privacy & Trust"),
    "support.md": ("support.html", "Support"),
    "release-notes.md": ("release-notes.html", "Release Notes"),
}
ASSETS = (
    "assets/docs.css",
    "assets/alerts-setup.png",
    "assets/delivery-preferences.png",
    "assets/delegation-subscribers.png",
)
PUBLIC_URLS = {
    "https://github.com/lindawa/ai-meeting-delegate-docs",
    "https://lindawa.github.io/ai-meeting-delegate-docs/",
}
PUBLIC_CONTACT_EMAIL = "lindawa@cisco.com"
PUBLIC_CONTACT_MAILTO = f"mailto:{PUBLIC_CONTACT_EMAIL}"


def check_public_text(text: str) -> None:
    """Catch common accidental private details; publication still needs review."""
    # Remove Markdown delimiters without losing adjacent text or link attributes.
    children = MarkdownIt("commonmark", {"html": False}).parseInline(text)[0].children or []
    email_text = "".join(
        "\n" if child.type in {"softbreak", "hardbreak"} else child.content
        for child in children
    )
    email_text += "\n" + "\n".join(
        str(value) for child in children for value in child.attrs.values()
    )
    for email in re.findall(
        r'''(?:"(?:[^"\\\r\n]|\\.)*"|[\w.!#$%&'*+/=?^`{|}~-]+)@[\w.-]+\.[\w-]+''',
        unescape(email_text),
    ):
        if email not in {"user@example.com", PUBLIC_CONTACT_EMAIL}:
            raise ValueError("Only the fictitious example and expressly authorized contact email are allowed")
    for link in re.findall(r"\bmailto:[^\s<>()\"'`]*", text, re.IGNORECASE):
        if link != PUBLIC_CONTACT_MAILTO:
            raise ValueError("Only the exact authorized contact mailto is allowed, without query or fragment")
    for address in re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", text):
        try:
            public = ipaddress.ip_address(address).is_global
        except ValueError:
            public = False
        if not public:
            raise ValueError("Non-public network address in documentation")
    for url in re.findall(r'https?://[^\s<>\)\("\']+', text):
        if url.rstrip(".,;") not in PUBLIC_URLS:
            raise ValueError("Unapproved URL in public documentation")
    if re.search(
        r"/(?:Users|home|root|opt|srv|var|mnt|private)/|"
        r"(?:ghp_|github_pat_|sk-)[A-Za-z0-9_]{20,}|"
        r"Bearer\s+[A-Za-z0-9._~+/-]{20,}|"
        r"\b[\w.-]+\.(?:internal|local)\b",
        text, re.IGNORECASE,
    ):
        raise ValueError("Potential private deployment detail or credential")


def read_source(source: Path, name: str) -> bytes:
    path = source / name
    if not path.is_file() or any(part.is_symlink() for part in (path, *path.parents)):
        raise ValueError(f"Missing or symlinked documentation source: {name}")
    return path.read_bytes()


def document(source: str) -> str:
    markdown = MarkdownIt("commonmark", {"html": False}).enable("table")

    def table_open(tokens, index, options, env):
        return '<div class="table-scroll" role="region" aria-label="Data handling details" tabindex="0">\n<table>\n'

    def table_close(tokens, index, options, env):
        return "</table>\n</div>\n"

    markdown.renderer.rules["table_open"] = table_open
    markdown.renderer.rules["table_close"] = table_close
    tokens = markdown.parse(source)
    slugs: dict[str, int] = {}
    for index, token in enumerate(tokens):
        if token.type in {"th_open", "td_open"}:
            alignment = token.attrs.pop("style", "").removeprefix("text-align:")
            if alignment in {"left", "center", "right"}:
                token.attrSet("class", f"align-{alignment}")
            if token.type == "th_open":
                token.attrSet("scope", "col")
        if token.type == "heading_open":
            heading = tokens[index + 1].content.lower()
            base = re.sub(r"[^a-z0-9 -]", "", heading).replace(" ", "-") or "section"
            count = slugs.get(base, 0)
            slugs[base] = count + 1
            token.attrSet("id", base if count == 0 else f"{base}-{count}")
        for child in token.children or []:
            if child.type == "link_open":
                href = child.attrGet("href") or ""
                parts = urlsplit(href)
                if parts.path in PAGES and not parts.scheme and not parts.netloc:
                    child.attrSet("href", href.replace(parts.path, PAGES[parts.path][0], 1))
    return markdown.renderer.render(tokens, markdown.options, {})


def page(body: str, filename: str, title: str) -> str:
    nav = "".join(
        f'<a href="{escape(target, quote=True)}"'
        + (' aria-current="page"' if target == filename else "")
        + f">{escape(label)}</a>"
        for target, label in PAGES.values()
    )
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'">
  <title>{escape(title)} | AI Meeting Delegate</title>
  <link rel="stylesheet" href="assets/docs.css">
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <div class="docs-layout">
    <aside class="sidebar">
      <a class="product-name" href="index.html">AI Meeting Delegate</a>
      <p class="docs-label">Documentation</p>
      <nav aria-label="Documentation">{nav}</nav>
      <a class="repository-link" href="https://github.com/lindawa/ai-meeting-delegate-docs">Guide source</a>
    </aside>
    <main id="main" tabindex="-1"><article>{body}</article>
      <footer>AI Meeting Delegate documentation</footer>
    </main>
  </div>
</body>
</html>
"""


class Links(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.links: list[str] = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if attributes.get("id"):
            self.ids.add(attributes["id"])
        if tag == "img":
            if not attributes.get("alt", "").strip():
                raise ValueError("Documentation images require descriptive alt text")
            src = attributes.get("src", "")
            if src not in ASSETS or not src.endswith(".png"):
                raise ValueError("Documentation images must be allowlisted local screenshots")
        for attribute in ("href", "src"):
            if attributes.get(attribute) is not None:
                self.links.append(attributes[attribute])


def validate_pages(pages: dict[str, str]) -> None:
    parsed = {}
    for filename, html in pages.items():
        parser = Links()
        parser.feed(html)
        parsed[filename] = parser
    for filename, parser in parsed.items():
        for link in parser.links:
            if link in PUBLIC_URLS or link == PUBLIC_CONTACT_MAILTO:
                continue
            parts = urlsplit(link)
            path = unquote(parts.path)
            if parts.scheme or parts.netloc or parts.query or path.startswith("/"):
                raise ValueError(f"Unapproved link in {filename}: {link}")
            target = path or filename
            if target not in pages and target not in ASSETS:
                raise ValueError(f"Unresolved or unapproved local link in {filename}: {link}")
            if parts.fragment and (target not in parsed or unquote(parts.fragment) not in parsed[target].ids):
                raise ValueError(f"Unresolved heading in {filename}: {link}")


def build(source: Path, output: Path) -> None:
    source = Path(source).absolute()
    output = Path(output).absolute()
    if output.is_symlink() or source.is_symlink():
        raise ValueError("Source and output must not be symlinks")
    source, output = source.resolve(), output.resolve()
    if source == output or source in output.parents or output in source.parents:
        raise ValueError("Documentation source and output must be separate directories")
    if output.exists():
        allowed = {target for target, _ in PAGES.values()} | set(ASSETS)
        if not output.is_dir():
            raise ValueError("Output must be a directory")
        for path in output.rglob("*"):
            name = path.relative_to(output).as_posix()
            if path.is_symlink() or not (
                (path.is_file() and name in allowed) or (path.is_dir() and name == "assets")
            ):
                raise ValueError("Refusing to replace output containing files outside the site allowlist")
    pages = {}
    for name, (filename, title) in PAGES.items():
        text = read_source(source, name).decode("utf-8")
        check_public_text(text)
        pages[filename] = page(document(text), filename, title)
        check_public_text(pages[filename])
    validate_pages(pages)
    assets = {name: read_source(source, name) for name in ASSETS}
    for name, data in assets.items():
        if name.endswith(".css"):
            css = data.decode("utf-8")
            check_public_text(css)
            if re.search(r"@import|@font-face|url\s*\(", css, re.IGNORECASE):
                raise ValueError("Documentation CSS must not load additional resources")
        elif not data.startswith(b"\x89PNG\r\n\x1a\n"):
            raise ValueError(f"Expected a PNG screenshot: {name}")
    # Validate everything before replacing an earlier artifact.
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="user-docs-", dir=output.parent) as temporary:
        stage = Path(temporary) / "site"
        (stage / "assets").mkdir(parents=True)
        for filename, html in pages.items():
            (stage / filename).write_text(html, encoding="utf-8")
        for name, data in assets.items():
            (stage / name).write_bytes(data)
        if output.exists():
            shutil.rmtree(output)
        stage.rename(output)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "_site",
                        help="Site directory; must be empty or contain only allowlisted site files (default: _site)")
    args = parser.parse_args()
    try:
        build(ROOT / "docs" / "user", args.output)
    except (ValueError, OSError) as error:
        parser.exit(1, f"Documentation build failed: {error}\n")
    print(f"Built {len(PAGES)} pages and {len(ASSETS)} local assets in {args.output}")


if __name__ == "__main__":
    main()
