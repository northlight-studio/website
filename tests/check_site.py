#!/usr/bin/env python3
"""Checks every page in site/ the way Vercel will serve it.

- Every page is well-formed: balanced tags, a doctype, lang, charset, viewport, title, description.
- Every internal link and asset resolves to a file, using Vercel's clean URLs (/barricade serves
  site/barricade/index.html, /about serves site/about.html).
- No inline scripts: vercel.json's Content-Security-Policy would block them.
- The words never say "we", "our" or "us": Northlight is one person.
- Every page is linked from another page, and the paths the outside world points at (App Store
  Connect's privacy and support links) keep resolving.
- An app's privacy policy (/<app>/privacy) says when it last changed and how to reach Northlight; its
  support page (/<app>/support) gives the email and links to the privacy policy.
- vercel.json is valid and points at site/.
"""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr",
        "path", "rect", "circle", "ellipse", "stop", "use"}
failures = []

# Paths other places link to, so they must keep working: who links to each.
OUTSIDE = {
    "/barricade/privacy": "App Store Connect (Barricade's privacy policy URL)",
    "/barricade/support": "App Store Connect (Barricade's support URL)",
}
# Northlight is one person: never "we", "our" or "us".
PLURAL = re.compile(r"\b(?:we|we're|we've|we'll|we'd|us|our|ours|ourselves)\b", re.IGNORECASE)
# What a visitor reads that isn't between tags.
READ_ATTRIBUTES = ("alt", "aria-label", "title", "placeholder")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def fail(page, message):
    failures.append(f"{page.relative_to(ROOT)}: {message}")


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.links, self.meta = [], [], {}
        self.doctype = self.lang = self.title = self.inline_script = False
        self.errors = []
        self.words, self.times = [], []
        self._in_title = False
        self._hidden = 0  # inside <script> or <style>, which nobody reads

    def handle_decl(self, decl):
        self.doctype = self.doctype or decl.lower() == "doctype html"

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html" and a.get("lang"):
            self.lang = True
        if tag == "meta":
            if "charset" in a:
                self.meta["charset"] = a["charset"]
            if a.get("name"):
                self.meta[a["name"]] = a.get("content", "")
        if tag == "title":
            self._in_title = True
        if tag == "script" and "src" not in a:
            self.inline_script = True
        if tag in ("script", "style"):
            self._hidden += 1
        if tag == "time":
            self.times.append(a.get("datetime") or "")
        self.words += [a[key] for key in READ_ATTRIBUTES if a.get(key)]
        if tag == "meta" and (a.get("name") == "description" or (a.get("property") or "").startswith("og:")):
            self.words.append(a.get("content") or "")
        for key in ("href", "src"):
            if a.get(key):
                self.links.append(a[key])
        if tag not in VOID:
            self.stack.append((tag, self.getpos()[0]))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.stack.pop()

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag in ("script", "style"):
            self._hidden = max(0, self._hidden - 1)
        if tag in VOID:
            return
        if not self.stack or self.stack[-1][0] != tag:
            self.errors.append(f"line {self.getpos()[0]}: </{tag}> doesn't close "
                               f"{'<' + self.stack[-1][0] + '>' if self.stack else 'anything'}")
            return
        self.stack.pop()

    def handle_data(self, data):
        if self._in_title and data.strip():
            self.title = True
        if not self._hidden:
            self.words.append(data)


# Paths vercel.json redirects somewhere else, or rewrites to a function (the Barricade download is
# api/barricade-download.js, which sends the browser to the newest release's file).
_VERCEL = json.loads((ROOT / "vercel.json").read_text())
REDIRECTS = {r.get("source") for r in _VERCEL.get("redirects", [])}
REDIRECTS |= {r.get("source") for r in _VERCEL.get("rewrites", [])}


def served(path):
    """The file Vercel serves for an internal URL path (or the redirect it answers with), or None."""
    path = path.split("#", 1)[0].split("?", 1)[0]
    if not path.startswith("/"):
        return None
    if path.rstrip("/") in REDIRECTS:
        return path
    rel = path.strip("/")
    candidates = [SITE / rel] if rel else []
    candidates += [SITE / rel / "index.html", SITE / f"{rel}.html"] if rel else [SITE / "index.html"]
    return next((c for c in candidates if c.is_file()), None)


pages = sorted(SITE.rglob("*.html"))
if not pages:
    print("no pages in site/")
    sys.exit(1)

linked_from = {}  # page -> the other pages that link to it

for page in pages:
    parser = Page()
    parser.feed(page.read_text(encoding="utf-8"))
    parser.close()
    for error in parser.errors:
        fail(page, error)
    for tag, line in parser.stack:
        fail(page, f"<{tag}> opened on line {line} is never closed")
    if not parser.doctype:
        fail(page, "missing <!doctype html>")
    if not parser.lang:
        fail(page, "missing <html lang>")
    if parser.meta.get("charset", "").lower() != "utf-8":
        fail(page, "missing <meta charset=\"utf-8\">")
    if "viewport-fit=cover" not in parser.meta.get("viewport", ""):
        fail(page, "missing the viewport meta")
    if not parser.title:
        fail(page, "missing a <title>")
    if not parser.meta.get("description"):
        fail(page, "missing a meta description")
    if parser.inline_script:
        fail(page, "has an inline <script>, which the Content-Security-Policy blocks")
    for link in parser.links:
        if link.startswith(("http://", "https://", "mailto:", "#")):
            continue
        if not link.startswith("/"):
            fail(page, f"relative link {link!r}: use a path from the site root")
        elif (target := served(link)) is None:
            fail(page, f"link {link!r} doesn't resolve to a file")
        elif target != page:
            linked_from.setdefault(target, set()).add(page)
    words = " ".join(parser.words)
    for word in sorted({w.lower() for w in PLURAL.findall(words)}):
        fail(page, f"says {word!r}: Northlight is one person, so never \"we\", \"our\" or \"us\"")
    # An app's privacy policy and support page: what App Store reviewers and people with a question need.
    parts = page.relative_to(SITE).parts
    app, kind = parts[:2] if len(parts) == 3 and parts[2] == "index.html" else (None, None)
    mailto = any(link.startswith("mailto:") for link in parser.links)
    if kind == "privacy":
        if not any(DATE.match(t) for t in parser.times):
            fail(page, "a privacy policy says when it last changed: <time datetime=\"YYYY-MM-DD\">")
        if not mailto:
            fail(page, "a privacy policy says how to reach Northlight: a mailto: link")
    if kind == "support":
        if not mailto:
            fail(page, "a support page gives Northlight's email: a mailto: link")
        if f"/{app}/privacy" not in parser.links:
            fail(page, f"a support page links to the privacy policy, /{app}/privacy")

for page in pages:
    if page != SITE / "index.html" and not linked_from.get(page):
        fail(page, "no other page links here")

for path, who in OUTSIDE.items():
    if served(path) is None:
        failures.append(f"{path} doesn't resolve, and {who} links to it")

try:
    config = json.loads((ROOT / "vercel.json").read_text())
    if config.get("outputDirectory") != "site":
        failures.append("vercel.json: outputDirectory should be \"site\"")
    if not config.get("cleanUrls"):
        failures.append("vercel.json: cleanUrls should be on (links are written without .html)")
    for rewrite in config.get("rewrites", []):
        destination = rewrite.get("destination", "")
        if destination.startswith("/api/") and not (ROOT / f"{destination.strip('/')}.js").is_file():
            failures.append(f"vercel.json: {rewrite.get('source')} is rewritten to {destination}, which has no file")
except (OSError, ValueError) as error:
    failures.append(f"vercel.json: {error}")

if failures:
    print("\n".join(failures))
    sys.exit(1)
print(f"{len(pages)} pages checked: well-formed, every internal link resolves, every page is linked, "
      "no inline scripts, never \"we\".")
