"""The parts every page shares: the header with its tabs, the icons, the footer, and the blocks the
pages are built from (an app's band, its icon, the row of other apps). build_pages.py fills them in.
"""
from pathlib import Path

import pictures

SITE = Path(__file__).resolve().parent.parent / "site"

# The tabs: the three projects furthest along, and About, which lists the rest. The name goes home.
TABS = [("Mochi", "/mochi"), ("Barricade", "/barricade"), ("Runway", "/runway"), ("About", "/about")]

# Every app, in the order the footer lists them, and the main three that "More from Northlight" offers.
APPS = [("mochi", "Mochi"), ("barricade", "Barricade"), ("runway", "Runway"), ("cosmopolis", "Cosmopolis"),
        ("lets-go", "Let's Go"), ("parcel", "Parcel")]
MAIN = ["mochi", "barricade", "runway"]
NAMES = dict(APPS)

ICONS = """<svg class="defs" aria-hidden="true"><defs>
<symbol id="barricade" viewBox="0 0 20 16"><rect x="4" y="3" width="2" height="12" rx="1" fill="#fff"/><rect x="14" y="3" width="2" height="12" rx="1" fill="#fff"/><rect x=".5" y="5.5" width="19" height="5" rx="1.2" fill="#FF6A13"/><path d="M3.7 6.5 2 9.5h2.3L6 6.5zm5 0L7 9.5h2.3L11 6.5zm5 0L12 9.5h2.3L16 6.5z" fill="#1D1D1F"/></symbol>
<symbol id="eye" viewBox="0 0 100 100"><circle cx="50" cy="50" r="6.5" fill="currentColor"/><path d="M50.0 23.0Q52.4 16.0 50.0 2.0Q47.6 16.0 50.0 23.0zM58.3 24.3Q62.8 18.4 64.8 4.3Q58.2 16.9 58.3 24.3zM65.9 28.2Q71.9 23.9 78.2 11.2Q68.0 21.1 65.9 28.2zM71.8 34.1Q78.9 32.0 88.8 21.8Q76.1 28.1 71.8 34.1zM75.7 41.7Q83.1 41.8 95.7 35.2Q81.6 37.2 75.7 41.7zM77.0 50.0Q84.0 52.4 98.0 50.0Q84.0 47.6 77.0 50.0zM75.7 58.3Q81.6 62.8 95.7 64.8Q83.1 58.2 75.7 58.3zM71.8 65.9Q76.1 71.9 88.8 78.2Q78.9 68.0 71.8 65.9zM65.9 71.8Q68.0 78.9 78.2 88.8Q71.9 76.1 65.9 71.8zM58.3 75.7Q58.2 83.1 64.8 95.7Q62.8 81.6 58.3 75.7zM52.8 76.9Q51.2 84.1 55.0 97.7Q55.9 83.6 52.8 76.9zM47.2 76.9Q44.1 83.6 45.0 97.7Q48.8 84.1 47.2 76.9zM39.0 74.7Q34.0 80.1 30.5 93.9Q38.4 82.0 39.0 74.7zM31.9 70.1Q25.5 73.7 17.9 85.7Q29.0 76.9 31.9 70.1zM26.6 63.5Q19.4 64.9 8.4 74.0Q21.8 69.1 26.6 63.5zM23.6 55.6Q16.2 54.7 3.0 60.0Q17.2 59.4 23.6 55.6zM23.1 47.2Q16.4 44.1 2.3 45.0Q15.9 48.8 23.1 47.2zM25.3 39.0Q19.9 34.0 6.1 30.5Q18.0 38.4 25.3 39.0zM29.9 31.9Q26.3 25.5 14.3 17.9Q23.1 29.0 29.9 31.9zM36.5 26.6Q35.1 19.4 26.0 8.4Q30.9 21.8 36.5 26.6z" fill="currentColor"/></symbol>
<symbol id="phone" viewBox="0 0 12 16"><rect x="1.5" y="1" width="9" height="14" rx="2.2" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M5 12.4h2" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></symbol>
<symbol id="down" viewBox="0 0 14 16"><path d="M7 1v9m0 0L3 6m4 4 4-4M1 14h12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
</defs></svg>"""

THEME = """<button class="theme" type="button" aria-label="Switch between light and dark"><svg class="moon" width="18" height="18" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 10.500A6.500 6.500 0 0 1 7.500 3 6.500 6.500 0 1 0 15 10.500z"/></svg><svg class="sun" width="18" height="18" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><circle cx="9" cy="9" r="3.200"/><path d="M9 1.500v1.800M9 14.700v1.800M1.500 9h1.800M14.700 9h1.800M3.700 3.700l1.300 1.300M13 13l1.300 1.300M3.700 14.300 5 13M13 5l1.300-1.300"/></svg></button>"""

# Each app that's out, on the App Store.
MOCHI_APP_STORE = "https://apps.apple.com/app/id6827337496"
# Mochi's support page, privacy policy and terms are served by Mochi's own server on its subdomain: the
# same pages the App Store listing, the app and Google's sign-in screen link to, so there is one copy.
MOCHI_HELP = "https://mochi.northlightai.info"
BARRICADE_APP_STORE = "https://apps.apple.com/app/id6834936682"
RUNWAY_APP_STORE = "https://apps.apple.com/app/id6826508624"


def caption(slug):
    """What a picture of an app says under it: drawn pictures are sample data, and say so. Mochi's are
    real screenshots."""
    if slug == "mochi":
        return "Mochi on iPhone"
    return f'{"The Barricade app" if slug == "barricade" else NAMES[slug]}, with sample data'


def app_icon(slug, small=False, alt=""):
    """An app's icon: its real icon, or for Barricade its drawn mark on black."""
    if slug == "barricade":
        width, height = (26, 21) if small else (38, 30)
        label = f' role="img" aria-label="{alt}"' if alt else ""
        return (f'<span class="icon barricade{" small" if small else ""}"{label}>'
                f'<svg width="{width}" height="{height}" aria-hidden="true"><use href="#barricade"/></svg></span>')
    size = 48 if small else 68
    return f'<img class="icon{" small" if small else ""}" src="/{slug}/icon.png" alt="{alt}" width="{size}" height="{size}">'


def _kind(slug):
    """Barricade's picture is a window of the Mac app (a smart block); every other app's is a phone."""
    return "shows-mac" if slug == "barricade" else "shows-phone"


def band(slug, status, headline, text, actions, picture, flip=False):
    """An app's band on the home page: its name, what it does and how to get it on one side, its picture
    on the other, all in the app's own colours. `flip` puts the picture on the left."""
    classes = ["band", "app-band", _kind(slug)] + (["flip"] if flip else []) + (["striped"] if slug == "barricade" else [])
    return f"""  <section class="wrap" aria-labelledby="{slug}-band">
    <div class="{" ".join(classes)}" style="{pictures.BANDS[slug]}" data-reveal>
      <div class="band-text">
        <div class="band-name">{app_icon(slug, small=True)}<b>{NAMES[slug]}</b><span class="chip">{status}</span></div>
        <h2 id="{slug}-band">{headline}</h2>
        <p>{text}</p>
        <div class="actions">{actions}<a class="see" href="/{slug}">See {NAMES[slug]} →</a></div>
      </div>
      <div class="band-pic">{picture}</div>
    </div>
  </section>"""


def band_hero(slug, headline, lede, get, picture, fine=""):
    """The top of an app's own page: a band in its colours with what it does and how to get it, and its
    picture crossing the band's bottom edge into the page."""
    stripe = " striped" if slug == "barricade" else ""
    note = f'\n      <span class="fine">{fine}</span>' if fine else ""
    return f"""  <section class="band band-hero {_kind(slug)}{stripe}" style="{pictures.BANDS[slug]}">
    <div class="wrap hero">
      {app_icon(slug, alt=f"{NAMES[slug]} app icon")}
      <h1>{headline}</h1>
      <p class="lede">{lede}</p>
      {get}{note}
    </div>
    <div class="wrap pic">{picture}</div>
  </section>
  <p class="wrap caption">{caption(slug)}</p>"""


def split_hero(slug, status, headline, lede, get, picture):
    """The top of the page of an app that's out: its words and how to get it on the left, and its screen
    on the right, rising from the band's bottom edge, so the app and the button share the first screen."""
    return f"""  <section class="band split-hero" style="{pictures.BANDS[slug]}">
    <div class="wrap split">
      <div class="split-text">
        <div class="band-name">{app_icon(slug, small=True, alt=f"{NAMES[slug]} app icon")}<b>{NAMES[slug]}</b><span class="chip">{status}</span></div>
        <h1>{headline}</h1>
        <p class="lede">{lede}</p>
        {get}
      </div>
      <div class="split-pic">{picture}</div>
    </div>
  </section>"""


def closeups(slug, rows, caption_text):
    """What an app does, each as a close-up of the screen that shows it beside a few words, alternating
    sides. Each row is (label, heading, text, close-up)."""
    html = "".join(f"""
    <div class="closeup{" flip" if i % 2 else ""}" data-reveal>
      <div class="closeup-pic">{picture}</div>
      <div class="closeup-text"><span class="label">{label}</span><h2>{head}</h2><p>{text}</p></div>
    </div>""" for i, (label, head, text, picture) in enumerate(rows))
    return f"""  <section class="wrap closeups" style="{pictures.BANDS[slug]}" aria-label="What {NAMES[slug]} does">{html}
    <p class="caption">{caption_text}</p>
  </section>"""


def end_band(slug, headline, get):
    """The end of an app's page: the way to get it again, so nobody has to scroll back up."""
    return f"""  <section class="wrap" aria-labelledby="{slug}-end">
    <div class="band end-band" style="{pictures.BANDS[slug]}" data-reveal>
      {app_icon(slug)}
      <h2 id="{slug}-end">{headline}</h2>
      {get}
    </div>
  </section>"""


def doc(slug, title, lede, body, updated=None):
    """A page of plain words for an app, like its privacy policy or its support page: the app's name,
    which goes back to its page, a heading, and one column of text that's easy to read. `updated` is
    (ISO date, the date as written) for a page that says when it last changed."""
    when = (f'\n      <p class="updated">Last updated <time datetime="{updated[0]}">{updated[1]}</time></p>'
            if updated else "")
    return f"""  <article class="wrap doc">
    <header class="doc-head">
      <a class="band-name doc-app" href="/{slug}">{app_icon(slug, small=True)}<b>{NAMES[slug]}</b></a>
      <h1>{title}</h1>
      <p class="lede">{lede}</p>{when}
    </header>
{body}
  </article>"""


def help_links(slug, here=None, outside=None):
    """An app's support and privacy pages, as one quiet row: under its own page, and at the end of each
    of the two (leaving out the one you're on). `outside` is the address of an app's own server when it
    keeps these pages itself (Mochi's, `MOCHI_HELP`), which also keeps its terms."""
    links = [("support", "Support"), ("privacy", "Privacy policy")] + ([("terms", "Terms of use")] if outside else [])
    root = outside or f"/{slug}"
    html = "".join(f'<a href="{root}/{path}">{name}</a>' for path, name in links if path != here)
    back = f'<a href="/{slug}">See {NAMES[slug]} →</a>' if here else ""
    return f"""  <nav class="wrap help" aria-label="Help with {NAMES[slug]}">
    <span>Help with {NAMES[slug]}</span>{html}{back}
  </nav>"""


def more_from(slug):
    """The end of an app's page: the main apps it isn't, so a visitor who came for one finds the rest."""
    others = "".join(f'<a href="/{s}">{app_icon(s, small=True)}<span>{NAMES[s]}</span></a>' for s in MAIN if s != slug)
    return f"""  <nav class="wrap more-from" aria-label="More from Northlight" data-reveal>
    <span>More from Northlight</span>{others}
  </nav>"""


def page(path, title, description, tab, body, cta=None, index=True):
    """A page. `tab` is the tab it lives under: its own, or About for a project without a tab. `cta` is
    the header's button for this page, (label, link), for an app you can get."""
    here = "/" + path.removesuffix("index.html").rstrip("/")

    def current(name, href):
        # "page" on the tab's own page; "true" on a page that lives under the tab (Cosmopolis, under About).
        return "" if name != tab else f' aria-current="{"page" if href == here else "true"}"'

    tabs = "".join(f'<a href="{href}"{current(name, href)}>{name}</a>' for name, href in TABS)
    get = f'<a class="get" href="{cta[1]}">{cta[0]}</a>' if cta else ""
    robots = "" if index else '\n<meta name="robots" content="noindex">'
    every = "".join(f'<a href="/{slug}">{name}</a>' for slug, name in APPS)
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{description}">{robots}
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="website">
<link rel="icon" href="/eye.svg" type="image/svg+xml">
<link rel="icon" href="/eye-64.png" type="image/png" sizes="64x64">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/styles.css">
<script src="/theme.js"></script>
<script src="/reveal.js" defer></script>
<script src="/nav.js" defer></script>
</head>
<body>
{ICONS}
<header class="top"><div class="wrap nav">
  <a class="word" href="/"><svg class="mark" width="26" height="26" aria-hidden="true"><use href="#eye"/></svg>Northlight</a>
  <nav class="tabs" aria-label="Main">{tabs}</nav>
  <div class="right">{THEME}{get}</div>
</div></header>

<main>
{body}
</main>

<footer class="foot"><div class="wrap"><span>© 2026 Northlight</span><nav class="every" aria-label="Every app">{every}<a href="/about">About</a></nav></div></footer>
</body>
</html>
"""
    return SITE / path, html
