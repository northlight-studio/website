#!/usr/bin/env python3
"""Writes the site's pages into site/.

Every page shares the same header (the studio's name and the tabs), icons and footer, from layout.py.
There's no build step on Vercel: the generated HTML is committed, and `./ci.sh` fails if it's out of
date. Edit the pages here, then run:  python3 tools/build_pages.py
"""
import sys

import pictures
from barricade_docs import BARRICADE_PRIVACY, BARRICADE_SUPPORT
from layout import BARRICADE_APP_STORE, MOCHI_APP_STORE, MOCHI_HELP, RUNWAY_APP_STORE, SITE, app_icon, band, band_hero, closeups, end_band, help_links, more_from, page, split_hero

# Mochi is on the App Store: a button to it, and on a bigger screen a code to scan with an iPhone.
GET_MOCHI = f"""<div class="get-app">
      <a class="button" href="{MOCHI_APP_STORE}">Get Mochi on the App Store</a>
      <a class="qr" href="{MOCHI_APP_STORE}"><img src="/mochi/app-store-qr.svg" alt="A code to scan with your iPhone's camera to open Mochi on the App Store" width="96" height="96"><span>App Store</span></a>
    </div>
    <span class="fine">For iPhone, with an Apple Watch app</span>"""

DOWNLOAD = '<a class="button" href="/barricade/download"><svg width="14" height="16" aria-hidden="true"><use href="#down"/></svg>Download for Mac</a>'
GET_IPHONE = f'<a class="button" href="{BARRICADE_APP_STORE}"><svg width="12" height="16" aria-hidden="true"><use href="#phone"/></svg>Get it for iPhone</a>'

# Barricade is out for Mac, and for iPhone on the App Store: a button for each, and on a bigger screen a
# code to scan with an iPhone.
GET_BARRICADE = f"""<div class="get-app">
      {DOWNLOAD}
      {GET_IPHONE}
      <a class="qr" href="{BARRICADE_APP_STORE}"><img src="/barricade/app-store-qr.svg" alt="A code to scan with your iPhone's camera to open Barricade on the App Store" width="96" height="96"><span>App Store</span></a>
    </div>"""

# Runway is out for iPhone: a button to the App Store, and on a bigger screen a code to scan.
GET_RUNWAY = f"""<div class="get-app">
      <a class="button" href="{RUNWAY_APP_STORE}">Get Runway on the App Store</a>
      <a class="qr" href="{RUNWAY_APP_STORE}"><img src="/runway/app-store-qr.svg" alt="A code to scan with your iPhone's camera to open Runway on the App Store" width="96" height="96"><span>App Store</span></a>
    </div>"""


def project(slug, name, title, description, headline, lede, status, picture, cards, fine="", get="", tab=None, cta=None):
    """A project's page: its band (icon, what it does, how to get it, a picture of it), three things it
    does for you, and the other apps. `get` replaces the status pill once the app is out: how to get it."""
    three = "".join(f'<div class="card" data-reveal><h2>{head}</h2><p>{text}</p></div>' for head, text in cards)
    get = get or f'<span class="soon">{status}</span>'
    return page(f"{slug}/index.html", title, description, tab or name, f"""{band_hero(slug, headline, lede, get, picture, fine)}

  <section class="wrap three" aria-label="What {name} does">
    {three}
  </section>

{more_from(slug)}""", cta=cta)


def card(slug, name, status, text, background, small=False):
    """A project's card on the About page: its icon, fading into the card, and a line about it."""
    size = 150 if small else 230
    return f"""<a class="product" href="/{slug}" data-reveal>
      <div class="pic" style="background:{background}"><img src="/{slug}/icon.png" alt="" width="{size}" height="{size}"></div>
      <div class="text"><span class="for">{status}</span><h2>{name}</h2><p>{text}</p><span class="more">See {name} →</span></div>
    </a>"""


def line(slug, name, text):
    """A project's row in the About page's list."""
    return (f'<a class="line" href="/{slug}" data-reveal>{app_icon(slug, small=True)}'
            f'<span><b>{name}</b><span>{text}</span></span><span class="go">→</span></a>')


def also(slug, name):
    """A project that's earlier on, as one quiet link under the home page's bands."""
    return f'<a href="/{slug}">{app_icon(slug, small=True)}<span>{name}</span></a>'


PAGES = [
    page("index.html", "Northlight", "Northlight makes calm apps for the things you keep meaning to do.", "Home", f"""  <section class="wrap hero home">
    <h1>Calm apps for the things you keep meaning to do.</h1>
  </section>

{band("mochi", "On the App Store", "A health coach that knows you.",
      "Mochi keeps your sleep, workouts, meals and habits in one place, and coaches you from all of it. For iPhone and Apple Watch.",
      f'<a class="button" href="{MOCHI_APP_STORE}">Get Mochi</a>', pictures.MOCHI)}

{band("barricade", "Out now for Mac and iPhone", "Say what you're there for.",
      "Barricade keeps you to it as you browse on your Mac, and it can't be ended early.",
      DOWNLOAD + GET_IPHONE, pictures.BARRICADE, flip=True)}

{band("runway", "On the App Store", "Grow what you're worth.",
      "What you earn, spend and invest in one place, and your next good move with money. For iPhone.",
      f'<a class="button" href="{RUNWAY_APP_STORE}">Get Runway</a>', pictures.RUNWAY)}

  <p class="wrap caption">Pictures of Barricade and Runway show sample data</p>

  <section class="wrap also" aria-labelledby="also" data-reveal>
    <h2 id="also">Also in the works</h2>
    <div class="also-apps">{also("cosmopolis", "Cosmopolis")}{also("lets-go", "Let's Go")}{also("parcel", "Parcel")}</div>
  </section>"""),

    page("barricade/index.html", "Barricade · say what you're there for",
         "Say what you're there for, and Barricade keeps you to it: every search, video and page on your Mac is checked against what you said, and the rest waits.",
         "Barricade", f"""{band_hero("barricade", "Say what you're there for. Barricade keeps you to it.",
                    "“YouTube, only guitar lessons, until 9 pm.” As you browse, every search, video and page is checked against what you said. The rest waits.",
                    GET_BARRICADE, pictures.BARRICADE, fine="Mac with macOS 15 or later, iPhone with iOS 17 or later")}

  <section class="wrap three" aria-label="Why Barricade">
    <div class="card" data-reveal><svg width="30" height="30" viewBox="0 0 30 30" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 3.500c.900 5.600 3.400 8.400 10 9.600-6.600 1.200-9.100 4-10 9.600-.900-5.600-3.400-8.400-10-9.600 6.600-1.200 9.100-4 10-9.600Z"/><path d="M24 21.500v5M21.500 24h5"/></svg><h2>Knows what you meant</h2><p>Not just a list of sites. It looks at each video and page and asks whether it fits what you said.</p></div>
    <div class="card" data-reveal><svg width="30" height="30" viewBox="0 0 30 30" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6" y="13" width="18" height="12" rx="3"/><path d="M10 13V9a5 5 0 0 1 10 0v4"/></svg><h2>Can't end early</h2><p>Once a smart block starts, it runs to the end. Taking Barricade off takes seven days.</p></div>
    <div class="card" data-reveal><svg width="30" height="30" viewBox="0 0 30 30" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="15" cy="11" r="5"/><path d="M6 25c1.500-4.500 5-7 9-7s7.500 2.500 9 7"/></svg><h2>One account, kept private</h2><p>Sign in with Apple, nothing more. Blocking happens on your Mac, and nothing a smart block reads is kept.</p></div>
  </section>

  <section class="wrap how" aria-labelledby="how">
    <h2 id="how" data-reveal>How it works</h2>
    <ol class="steps">
      <li data-reveal><i>1</i><b>Say what you're there for</b><span>“Reddit, only r/learnpython, for an hour.” Barricade reads it back to you before it starts.</span></li>
      <li data-reveal><i>2</i><b>Browse as usual</b><span>What fits opens. What doesn't gets a calm page that says why, and when it's over.</span></li>
      <li data-reveal><i>3</i><b>See how it went</b><span>What it let through and what it held back. Too loose? Sharpen the wording.</span></li>
    </ol>
  </section>

  <section class="wrap plain-blocks" aria-labelledby="plain">
    <h2 id="plain" data-reveal>Plain blocks too</h2>
    <p data-reveal>Block a site, an app or a whole category: always, for a while, on a schedule, or a few opens a day.</p>
    <ul class="chips" data-reveal><li>Social media</li><li>Video</li><li>News</li><li>Games</li><li>Gambling</li><li>Shopping</li><li>Adult content</li></ul>
  </section>

  <section class="wrap plain-blocks" aria-labelledby="iphone">
    <h2 id="iphone" data-reveal>On your iPhone too</h2>
    <p data-reveal>Block apps, whole categories and sites: always, for a while, or on a schedule. A block can always be made stricter, and taking one off means waiting days, not seconds.</p>
    <a class="button quiet" href="{BARRICADE_APP_STORE}" data-reveal><svg width="12" height="16" aria-hidden="true"><use href="#phone"/></svg>Get Barricade on the App Store</a>
  </section>

{help_links("barricade")}

{more_from("barricade")}""", cta=("Download", "/barricade/download")),

    BARRICADE_PRIVACY,
    BARRICADE_SUPPORT,

    page("mochi/index.html", "Mochi: Health Coach · an AI coach that knows you",
         "Mochi is an AI health coach that knows your sleep, workouts, meals and habits, and helps you get where you're going. On the App Store for iPhone.",
         "Mochi", f"""{split_hero("mochi", "On the App Store", "A health coach that knows you.",
                     "Mochi keeps your sleep, workouts, meals and habits in one place, and coaches you from all of it, one day at a time.",
                     GET_MOCHI, pictures.MOCHI)}

  <section class="wrap glance" aria-labelledby="glance" data-reveal>
    <span class="label">Your day at a glance</span>
    <h2 id="glance">Your whole day on one screen.</h2>
    <p>Sleep, recovery, activity and weight, and what's left to eat today.</p>
    {pictures.MOCHI_GLANCE}
  </section>

{closeups("mochi", [
    ("Ask anything", "Ask why you're tired.",
     "Or whether your training is paying off, or what to eat after a long run. Mochi answers from your own numbers, with a chart and a clear next step.",
     pictures.MOCHI_ASK),
    ("Less bookkeeping", "Log a meal with a photo.",
     "Snap it and Mochi works out what's in it. Sleep, steps and heart rate come in from Apple Health, so nothing is typed twice.",
     pictures.MOCHI_FOOD),
    ("Every set counted", "See where you beat last time.",
     "Each session, set by set. On Apple Watch, Mochi counts your reps and times your rest, so the phone can stay in your bag.",
     pictures.MOCHI_WORKOUTS),
], "Close-ups from Mochi on iPhone")}

{end_band("mochi", "Start with today.", GET_MOCHI)}

{help_links("mochi", outside=MOCHI_HELP)}

{more_from("mochi")}""", cta=("Get Mochi", MOCHI_APP_STORE)),

    project("runway", "Runway", "Runway · grow what you're worth",
            "Runway shows what you earn, spend and invest in one place, and works out your next good move with you. On the App Store for iPhone.",
            "Grow what you're worth.",
            "Runway shows what you earn, spend and invest in one place, and works out your next good move with you. For iPhone.",
            "On the App Store", pictures.RUNWAY, [
                ("See the whole picture", "Your net worth, and what moved it this month: what you earned, what you spent, and what your investments did."),
                ("Find the next move", "Cut a bill you forgot about, ask for the raise, put idle cash to work. Each move shows what it's worth in a year."),
                ("Head for the job you want", "Lay out the path to the job you want, and see what each step along it does to your net worth."),
            ], fine="iPhone with iOS 17 or later. Runway only reads your accounts. It can't move your money.",
            get=GET_RUNWAY, cta=("Get Runway", RUNWAY_APP_STORE)),

    project("cosmopolis", "Cosmopolis", "Cosmopolis · a city of learning",
            "Cosmopolis is a city of learning: the great books first, then math, physics, chemistry and more, with short courses and a guide to ask. In the works for iPhone.",
            "A city of learning.",
            "Start with the great books, then math, physics, chemistry and more. Short courses, a guide to ask when something doesn't land, and other people to learn with. For iPhone.",
            "In the works", pictures.COSMOPOLIS, [
                ("Every subject, one city", "Literature has its halls already, and statistics its first lessons. Physics, chemistry and more are on the way."),
                ("Short courses", "Lessons you can finish in one sitting, out loud on a walk if you like, with a guide to ask when something doesn't land."),
                ("Learn with people", "Read alongside friends, or sit at a table with Nietzsche, Dostoevsky and Camus and argue it out."),
            ], tab="About"),

    project("lets-go", "Let's Go", "Let's Go · what's on tonight, a walk away",
            "Let's Go is a live map of things to do within walking distance, and tells you the one worth leaving the house for. In the works for iPhone.",
            "See what's on tonight, a walk away.",
            "Let's Go is a live map of things to do within walking distance: pickup games, runs, shows, and neighbors cooking. It tells you the one worth leaving the house for. For iPhone.",
            "In the works", pictures.LETS_GO, [
                ("A map of tonight", "Everything on in the next few hours, close enough to walk to."),
                ("One good suggestion", "Wren, the guide, learns what you actually show up for and picks the one thing worth going to."),
                ("Phone away", "Once you're out, it gets out of the way: directions as a buzz in your pocket, and the night written up for you in the morning."),
            ], tab="About"),

    project("parcel", "Parcel", "Parcel · from an idea to a house you can build",
            "Describe the home you want. Parcel designs it, checks that it can be built, prices it, and finds land it fits on. In the works.",
            "From an idea to a house you can build.",
            "Describe the home you want. Parcel designs it, checks that it can be built, prices it, and finds land it fits on. For the web and iPhone.",
            "In the works", pictures.PARCEL, [
                ("Describe it", "Say what you want in your own words, or add a sketch. Parcel draws real floor plans and a picture of every room."),
                ("Know what it costs", "A price for each part of the build, where you plan to build it, and the changes that would save the most."),
                ("Know what it takes", "The permits, the people and the schedule, in a brief you can hand to an architect."),
            ], fine="Early numbers, marked as early. They don't replace an architect or a builder's bid.", tab="About"),


    page("about/index.html", "About · Northlight", "Northlight makes calm apps for the things you keep meaning to do.",
         "About", f"""  <section class="wrap hero">
    <h1>Calm tools for the habits you chose.</h1>
    <p class="lede">Northlight makes apps for the everyday things that are hard to stick to: how you train, what you spend, what you read, what you block.</p>
  </section>

  <section class="wrap name" data-reveal>
    <div>
      <h2>The name</h2>
      <p>North light is the steady, even light from a north-facing window. Painters like to work by it because it stays the same all day.</p>
      <p>That's how a Northlight app is meant to feel: calm, clear, and the same on a good day as on a hard one.</p>
    </div>
  </section>

  <section class="wrap ways" aria-labelledby="ways">
    <h2 id="ways" data-reveal>How the apps are made</h2>
    <div class="three plain">
      <div data-reveal><h3>Small on purpose</h3><p>Each app does one job and does it properly.</p></div>
      <div data-reveal><h3>Calm to use</h3><p>No noise, no clutter. Open it, do the thing, get on with your day.</p></div>
      <div data-reveal><h3>Used every day</h3><p>Each app is used daily by the person who makes it. Anything annoying gets fixed.</p></div>
    </div>
  </section>

  <section class="wrap list" aria-labelledby="apps">
    <h2 id="apps" data-reveal>The apps</h2>
    {line("mochi", "Mochi", "A health coach that knows you. For iPhone, on the App Store.")}
    {line("barricade", "Barricade", "Say what you're there for, and it keeps you to it. For Mac and iPhone.")}
    {line("runway", "Runway", "Grow what you're worth. For iPhone, on the App Store.")}
  </section>

  <section class="wrap works later" aria-labelledby="more">
    <h2 id="more" data-reveal>Also in the works</h2>
    <p class="sub" data-reveal>Earlier on, and each with a page of its own.</p>
    <div class="apps three-up">
    {card("cosmopolis", "Cosmopolis", "For iPhone", "A city of learning: the great books first, then math, physics and more.", "#12261B", small=True)}
    {card("lets-go", "Let's Go", "For iPhone", "A live map of what's on tonight within a walk, and the one thing worth going to.", "#FFFFFF", small=True)}
    {card("parcel", "Parcel", "For the web and iPhone", "Describe the home you want. See it designed, checked and priced.", "#17263A", small=True)}
    </div>
  </section>"""),
]


def main():
    check = "--check" in sys.argv
    stale = []
    for path, html in PAGES:
        if check:
            if not path.is_file() or path.read_text(encoding="utf-8") != html:
                stale.append(str(path.relative_to(SITE.parent)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(html, encoding="utf-8")
    if stale:
        print("Out of date (run python3 tools/build_pages.py): " + ", ".join(stale))
        sys.exit(1)
    print(f"{len(PAGES)} pages {'up to date' if check else 'written'}.")


if __name__ == "__main__":
    main()
