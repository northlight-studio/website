"""The pictures of each app that the pages show, and the colours each app's band is painted in.

A picture is a smart block in Barricade or a phone for each iPhone app, drawn in HTML and CSS
(site/styles.css: .app and .smart for the smart block, .phone for a phone), in the app's own colours, and always
sample data, captioned so (layout.py, `caption`). Mochi, which is out, shows real screenshots instead.
"""


def band(band, ink, dim, hue):
    """An app's colours for its band on the home page and the top of its own page: the band itself, its
    text, its quieter text, and its accent (the button). The same in light and dark: they're the app's."""
    return f"--band:{band};--band-ink:{ink};--band-dim:{dim};--band-hue:{hue}"


# Each band takes its colours from the app's icon and screens.
BANDS = {
    "mochi": band("#0A120E", "#F2F5F1", "#A9B5AD", "#FAC79E"),
    "barricade": band("#1D1D1F", "#F2F2F4", "#A3A3AC", "#FF6A13"),
    "runway": band("#00152E", "#EEF3FA", "#9FB0C6", "#B7C9E0"),
    "cosmopolis": band("#12261B", "#EEEAE2", "#B8B2A5", "#CDAA63"),
    "lets-go": band("#0D0C12", "#F6F2EA", "#A8A3B3", "#FF5B3A"),
    "parcel": band("#17263A", "#ECE7DC", "#A9B1BA", "#F5B65A"),
}


def judged(fits, title, kind):
    """One row of a smart block's log: something it let through or held back."""
    mark = '<span class="mark ok">✓</span>' if fits else '<span class="mark no">✕</span>'
    held = "" if fits else ' class="held"'
    return f'<li>{mark}<span{held}>{title}</span><span class="kind">{kind}</span></li>'


BARRICADE = f"""<div class="app smart" role="img" aria-label="A smart block in the Barricade app: YouTube, only guitar lessons, until 9 pm. Lessons are let through; a fails video and Shorts are held back">
        <div class="app-stripe"></div>
        <div class="smart-head" aria-hidden="true"><small>Smart block · until 9:00 pm</small>
          <div class="sentence">Block <u>YouTube</u> except <u>guitar lessons</u> until <u>9 pm</u></div></div>
        <ul class="judged" aria-hidden="true">
          {judged(True, "Fingerstyle for beginners, lesson 4", "Video")}
          {judged(True, "“barre chords without pain”", "Search")}
          {judged(False, "Top 50 guitar fails of the year", "Video")}
          {judged(False, "Shorts", "Feed")}
          {judged(True, "Travis picking, slowed down", "Video")}
        </ul>
        <div class="smart-foot" aria-hidden="true"><span>23 let through · 9 held back today</span><span>Ends in 1 h 40 min</span></div>
      </div>"""


def phone(label, colours, screen):
    """A phone showing one screen of an app. `colours` sets the screen's own palette."""
    return f"""<div class="phone" role="img" aria-label="{label}" style="{colours}">
        <div class="scr" aria-hidden="true">
{screen}
        </div>
      </div>"""


def screenshot(src, label):
    """A phone showing a real screenshot of an app (600 by 1300, in the app's folder under screens/)."""
    return f"""<div class="phone shot">
        <img src="{src}" alt="{label}" width="600" height="1300">
      </div>"""


def closeup(src, label, width, height):
    """A close-up: the part of a real screenshot that makes a point, cut out at a size you can read."""
    return f'<img class="closeup-img" src="{src}" alt="{label}" width="{width}" height="{height}">'


# Mochi's pictures are real screenshots from the app, not sample data, so they're captioned as Mochi:
# its Home screen in a phone, and close-ups cut from its screens (site/mochi/screens/*-closeup.webp).
MOCHI = screenshot("/mochi/screens/home.webp", "Mochi's Home screen: today's sleep, recovery, activity and weight, and the calories and protein left for the day")
MOCHI_GLANCE = closeup("/mochi/screens/glance-closeup.webp", "Mochi's Home tiles: sleep 8 hours 50 minutes, recovery 68 milliseconds HRV, 1,070 active calories, weight 148.9 pounds, and 1,604 calories and 116 grams of protein left", 847, 820)
MOCHI_ASK = closeup("/mochi/screens/ask-closeup.webp", "Asking Mochi how the week's sleep has been: it averaged 7 hours 38 minutes, with a chart of each night", 880, 963)
MOCHI_FOOD = closeup("/mochi/screens/food-closeup.webp", "Mochi's Food screen: 542 of 2,145 calories and 29 of 145 grams of protein so far, with lunch logged", 880, 696)
MOCHI_WORKOUTS = closeup("/mochi/screens/workouts-closeup.webp", "Mochi's Workouts screen: 1,071 of 1,200 active calories, cardio and legs, and the sets that beat last time", 847, 1285)

# Runway shares Pulse's Midnight Bronze look: near-black, peach for what's yours, green for good news.
RUNWAY = phone("Runway's Home screen: net worth and its line over the year, what moved it this month, and a suggested move",
               "--scr:#040405;--ink:#FFFFFF;--dim:#9A9AA0;--card:#17171A;--hue:#B7C9E0", """          <span class="p-eye">Net worth</span>
          <div class="p-big">$48,210</div>
          <span style="color:#4FD182">Up $1,340 this month</span>
          <svg class="p-art" viewBox="0 0 264 84" aria-hidden="true"><path d="M2 70C30 66 44 60 66 58s34 4 54-6 30-6 48-16 34-8 50-18 26-6 44-10" fill="none" stroke="#B7C9E0" stroke-width="2.4" stroke-linecap="round"/><circle cx="262" cy="8" r="4" fill="#B7C9E0"/></svg>
          <div class="p-tiles">
            <div class="p-card"><span class="p-eye">Earned</span><b>$5,200</b></div>
            <div class="p-card"><span class="p-eye">Spent</span><b>$3,610</b></div>
            <div class="p-card"><span class="p-eye">Kept</span><b>31%</b></div>
          </div>
          <div class="p-card"><span class="p-eye" style="color:#FAC79E">A move worth making</span><span>$4,100 is sitting in checking. In savings it would earn about $14 a month.</span></div>
          <div class="p-card"><div class="p-row"><span>This week</span><span class="p-dim">$212 of $350</span></div></div>""")

COSMOPOLIS = phone("Cosmopolis's Atrium: the quote of the day, and the subjects as arched doors",
               "--scr:#0B0F0E;--ink:#EEEAE2;--dim:#B8B2A5;--card:#121816;--hue:#CDAA63", """          <span class="p-eye">Good evening</span>
          <div class="p-serif">I love the sticky little leaves as they open in spring.</div>
          <span class="p-dim">Dostoevsky, The Brothers Karamazov</span>
          <div class="p-tiles doors">
            <div><svg viewBox="0 0 60 84" aria-hidden="true"><path d="M5 82V32a25 25 0 0 1 50 0v50z" fill="#121816" stroke="#CDAA63" stroke-width="1.6"/><path d="M30 12v70" stroke="#6F5523" stroke-width="1.2"/></svg><span>Letters</span></div>
            <div><svg viewBox="0 0 60 84" aria-hidden="true"><path d="M5 82V32a25 25 0 0 1 50 0v50z" fill="#121816" stroke="#8FA8E6" stroke-width="1.6"/><path d="M30 12v70" stroke="#3E4A66" stroke-width="1.2"/></svg><span>Mathematics</span></div>
            <div><svg viewBox="0 0 60 84" aria-hidden="true"><path d="M5 82V32a25 25 0 0 1 50 0v50z" fill="#121816" stroke="#D98E70" stroke-width="1.6"/><path d="M30 12v70" stroke="#6A4435" stroke-width="1.2"/></svg><span>History</span></div>
          </div>
          <div class="p-card"><span class="p-eye p-hue">Up next</span><b>The Russians, lesson 3</b><span class="p-dim">About ten minutes</span></div>""")

LETS_GO = phone("Let's Go's map at night: glowing pins for what's on nearby, a ring showing a ten-minute walk, and one suggestion",
                "--scr:#0D0C12;--ink:#F6F2EA;--dim:#A8A3B3;--card:#24212C;--hue:#FF5B3A", """          <span class="p-eye">Tonight, near you</span>
          <svg class="p-art map" viewBox="0 0 264 250" aria-hidden="true"><path d="M-10 60h290M-10 130h290M-10 200h290M50-10v270M132-10v270M214-10v270" stroke="#24212C" stroke-width="9"/><path d="M-10 250 280 20" stroke="#24212C" stroke-width="6"/><circle cx="132" cy="130" r="92" fill="none" stroke="#7FB2FF" stroke-width="1.4" stroke-dasharray="3 6"/><circle cx="132" cy="130" r="7" fill="#0A84FF" stroke="#F6F2EA" stroke-width="2"/><circle cx="186" cy="84" r="20" fill="#FF5B3A" opacity=".22"/><circle cx="186" cy="84" r="8" fill="#FF5B3A"/><circle cx="70" cy="176" r="16" fill="#FFB547" opacity=".22"/><circle cx="70" cy="176" r="7" fill="#FFB547"/><circle cx="212" cy="196" r="14" fill="#4FD08E" opacity=".22"/><circle cx="212" cy="196" r="6" fill="#4FD08E"/><circle cx="60" cy="52" r="12" fill="#FF9A80" opacity=".22"/><circle cx="60" cy="52" r="5" fill="#FF9A80"/></svg>
          <div class="p-card"><span class="p-eye p-hue">Wren</span><span>Pickup soccer at the park. Four of six are in, and it's a six-minute walk. Leave by 6:40.</span><span class="p-btn">I'm in</span></div>""")

PARCEL = phone("Parcel showing a house: its floor plan, an early price, and what has been checked",
               "--scr:#0E1214;--ink:#ECE7DC;--dim:#9AA19F;--card:#151B1E;--hue:#F5B65A", """          <span class="p-eye">The hillside house</span>
          <svg class="p-art" viewBox="0 0 264 150" aria-hidden="true"><rect x="6" y="6" width="252" height="138" fill="#151B1E" stroke="#ECE7DC" stroke-width="2.4"/><path d="M110 6v84M6 90h160M166 90v54M190 6v48M190 54h68" stroke="#ECE7DC" stroke-width="1.6" fill="none"/><path d="M110 40v22M70 90h22" stroke="#151B1E" stroke-width="3"/><text x="58" y="52" fill="#9AA19F" font-size="10" text-anchor="middle">Kitchen</text><text x="150" y="52" fill="#9AA19F" font-size="10" text-anchor="middle">Living</text><text x="224" y="34" fill="#9AA19F" font-size="10" text-anchor="middle">Bath</text><text x="86" y="122" fill="#9AA19F" font-size="10" text-anchor="middle">Bedroom</text><text x="212" y="104" fill="#9AA19F" font-size="10" text-anchor="middle">Studio</text></svg>
          <span class="p-eye">Early estimate</span>
          <div class="p-big">$612,000</div>
          <div class="p-card">
            <div class="p-row"><span>Structure</span><span style="color:#4CC38A">Checked</span></div>
            <div class="p-row"><span>Energy rules</span><span style="color:#4CC38A">Checked</span></div>
            <div class="p-row"><span>The slope</span><span class="p-hue">Needs a soils report</span></div>
          </div>""")
