"""Barricade's privacy policy and support page: /barricade/privacy and /barricade/support. App Store
Connect links to both, so they must keep working at these paths (tests/check_site.py checks).

The words follow what Barricade really does (the barricade repo: focus/relay/README.md "What it keeps",
ios/README.md, ios/Barricade/Account.swift). When Barricade changes what leaves a device, change the
policy here and its date. build_pages.py adds both to the site.
"""
from layout import doc, help_links, page

EMAIL = "yasserpulseai@gmail.com"
MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
UPDATED = ("2026-11-30", "November 30, 2026")
OPENAI_POLICY = "https://openai.com/enterprise-privacy/"
APPLE_POLICY = "https://www.apple.com/legal/privacy/"
DOWNLOAD = ("Download", "/barricade/download")

PRIVACY = f"""    <p>Barricade is an app for iPhone and Mac, made and published by Yasser Ali under the name Northlight. Questions about this policy, or about your information, go to {MAIL}.</p>

    <h2 id="short">In short</h2>
    <ul>
      <li>What you block, and when, stays on your devices. When it's shared between them, it's locked so only your devices can read it.</li>
      <li>No ads, no analytics and no tracking. Barricade has no code from other companies that collects data.</li>
      <li>Barricade's server keeps only what accounts, syncing and Barricade Plus need. It never keeps what you search for, watch or type.</li>
      <li>During a smart block, the searches and videos being checked go to OpenAI to be judged. Barricade keeps none of them.</li>
      <li>Northlight never sells your information or shares it with anyone for ads.</li>
    </ul>

    <h2 id="device">What stays on your device</h2>
    <p>These are kept on your iPhone or Mac:</p>
    <ul>
      <li>What's blocked, and when.</li>
      <li>The apps and categories you pick from Apple's Screen Time list. Apple gives Barricade a stand-in for each one, not its name.</li>
      <li>The note you write for the block screen.</li>
      <li>Your wins: how many times you let something go.</li>
      <li>Your name and email from Sign in with Apple, kept on your iPhone to show who's signed in. Barricade's server doesn't keep them.</li>
    </ul>
    <p>If you're signed in, your site blocks and categories are also shared with your other devices, like a Mac you've linked. They're locked on your device with a key only your devices have (it's kept in your iCloud Keychain), so Barricade's server passes them along without being able to read them. Blocked apps, smart blocks and your note aren't shared.</p>

    <h2 id="server">What Barricade's server keeps</h2>
    <p>Barricade has a small server of its own, hosted on Railway, for accounts, Barricade Plus, syncing and smart blocks. This is everything it keeps:</p>
    <ul>
      <li><b>Your account.</b> When you sign in, your iPhone sends the server Apple's proof of sign-in. The server checks it with Apple, keeps only a scrambled form (a SHA-256 hash) of Apple's ID for you, and gives your account a random ID of its own. It doesn't keep your name or email.</li>
      <li><b>Your devices.</b> Each iPhone or Mac gets its own random key for talking to the server, and the server keeps only a scrambled form of that key. It also notes whether each device is an iPhone or a Mac, when it was added, and when it last synced. A Mac that isn't linked to an iPhone gets an account of its own, with no Apple ID behind it.</li>
      <li><b>Barricade Plus.</b> If you subscribe: which plan, when it runs until, and Apple's number for the purchase. These are checked with Apple, and Apple tells the server when Plus renews, ends or is refunded.</li>
      <li><b>Mac link codes</b>, for 10 minutes while a Mac waits for your iPhone to approve it.</li>
      <li><b>Sync.</b> The locked bundles passing between your devices, which the server can't open. It keeps at most the newest 500, up to 4 MB, and none older than 90 days.</li>
      <li><b>Counts that stop the server being overused</b>, kept by account or by a scrambled form of your internet address. They delete themselves within two days.</li>
    </ul>
    <p>The server never keeps your goals, searches, video titles, what you type, what you block or your internet address in a form it can read, and it doesn't keep a log of requests.</p>

    <h2 id="smart">Smart blocks and OpenAI</h2>
    <p>A smart block lets part of YouTube through, like “YouTube, only cooking videos”. While one is on, Barricade sends OpenAI what the smart block lets through, along with the YouTube searches, results and video titles it needs to check, and OpenAI answers whether each one fits. Focus, which holds YouTube to what you came for, works the same way. Outside a smart block or Focus, nothing you search for or watch is sent.</p>
    <ul>
      <li>With Barricade Plus, or the free daily allowance, it goes through Barricade's server, which passes it to OpenAI and keeps none of it.</li>
      <li>If you use an OpenAI key of your own, it goes straight from your device to OpenAI.</li>
    </ul>
    <p>On the Mac, what you type into the box that asks what to block (like “chess sites”) goes to OpenAI the same way, through Barricade's server, to be turned into a list for you to check. The server keeps none of it.</p>
    <p>OpenAI handles what it receives under its own rules for its API: <a href="{OPENAI_POLICY}">how OpenAI handles API data</a>.</p>

    <h2 id="apple">Apple</h2>
    <p>Apple handles Sign in with Apple, and payment for Barricade Plus through the App Store. Barricade never sees your card or your Apple ID password. On iPhone, the blocking itself is done by Apple's Screen Time, on your iPhone. Apple's own <a href="{APPLE_POLICY}">privacy policy</a> covers what Apple does.</p>

    <h2 id="other">Other connections</h2>
    <ul>
      <li>So that changing your device's clock can't shorten an unlock wait, Barricade asks a well-known website for the time: Apple, Cloudflare or Google from your iPhone, and Apple's or DigiCert's time service from your Mac, which only gets a fingerprint of the request.</li>
      <li>To check a YouTube video during a smart block, Barricade may ask YouTube for its title.</li>
      <li>The Mac app checks GitHub for new versions of Barricade.</li>
    </ul>
    <p>None of these send anything about you, though like any connection they show the site your internet address.</p>

    <h2 id="delete">Deleting your information</h2>
    <ul>
      <li><b>Signing out</b> drops your device's key on Barricade's server, so that device is no longer connected. Your name and email stay on your iPhone for the next time you sign in.</li>
      <li><b>Deleting your account</b> (in Barricade on your iPhone: Settings, tap your name, then Delete account) removes your account from the server, along with every device's key, the record of your Barricade Plus and any sync bundles waiting. Your name and email are removed from your iPhone too. Your blocks stay on.</li>
      <li><b>Cancelling Barricade Plus</b> happens in the App Store: on your iPhone, open Settings, tap your name, then Subscriptions. Deleting your account doesn't cancel it.</li>
    </ul>
    <p>For questions about what's kept, or help removing it, email {MAIL}.</p>

    <h2 id="children">Children</h2>
    <p>Barricade isn't meant for children under 13, and Northlight doesn't knowingly collect information from them. Barricade's server never keeps anyone's name, email or age.</p>

    <h2 id="changes">Changes to this policy</h2>
    <p>When this policy changes, the new version goes on this page and the date at the top changes with it.</p>"""

SUPPORT = f"""    <h2 id="contact">Get in touch</h2>
    <p>Email {MAIL}. Northlight is one person, Yasser Ali, who reads every message and replies within a couple of working days. It helps to say whether it's about your iPhone or your Mac, and what you expected to happen.</p>

    <h2 id="plus">Barricade Plus</h2>
    <p>During a smart block, like “YouTube, only cooking videos”, Barricade checks every YouTube search and video against it and lets through only what fits. Barricade Plus does that checking, on your iPhone and on any Mac you link to it. Everything else in Barricade works without it.</p>
    <ul>
      <li><b>Price.</b> Plus starts with a free two-week trial, then it's $5.99 a month. The App Store shows the price where you live.</li>
      <li><b>Cancel</b> on your iPhone: open Settings, tap your name, then Subscriptions, and choose Barricade Plus. Cancel at least a day before the trial ends and you won't be charged. Cancelling never takes a block off.</li>
      <li><b>On a new iPhone</b>, sign in to Barricade with the same Apple ID you bought Plus with, and it usually comes back by itself. If it doesn't, go to Settings, then Barricade Plus, and tap Restore purchases.</li>
      <li><b>On a Mac</b>, open Barricade, start a smart block and choose Get a code. Then, on your iPhone, go to Settings, then Barricade Plus, and type the code.</li>
    </ul>

    <h2 id="unlock">Unlocking, and why there's no off switch</h2>
    <p>Barricade is made for the moment you'd give in, so nothing comes off on the spot. You can add to a block, make it longer or make it stricter at any time. Taking anything off waits until an unlock wait has passed: 3, 7, 14 or 30 days, picked when you set Barricade up. The wait can be made longer, never shorter.</p>
    <p>On iPhone, it takes three steps:</p>
    <ol>
      <li>In Settings (the round button at the top left), tap Unlock Barricade, type “unlock” and start the wait. Every block stays on.</li>
      <li>Wait it out. You can stop whenever you like. The time is checked online, so changing your iPhone's clock doesn't speed it up.</li>
      <li>When the wait is over, choose what comes off: one block, a few, or all of them. Taking more off later needs another wait. Turning Barricade off completely is there too.</li>
    </ol>
    <p>A smart block can't be ended early. It ends at the time you set.</p>
    <p>On a Mac, unlocking takes the same kind of wait, seven days unless you chose another. Open Terminal, type <code>sudo barricade unlock</code> and follow what it asks. Every site stays blocked until the wait ends; then <code>sudo barricade uninstall</code> takes Barricade off.</p>
    <p>Northlight can't take a block off for you or shorten a wait. There's no back door, on purpose. If something seems broken, write anyway.</p>

    <h2 id="delete">Deleting your account</h2>
    <p>In Barricade on your iPhone, open Settings, tap your name at the top, then Delete account. That removes your account from Barricade's server, with your devices, the record of your Barricade Plus and anything waiting to sync, and removes your name and email from your iPhone. Every block stays on.</p>
    <p>Deleting your account doesn't cancel Barricade Plus, so cancel it in Subscriptions first. To stop using your Apple ID with Barricade as well, open the Settings app, tap your name, then Sign-In &amp; Security, then Sign in with Apple.</p>

    <h2 id="privacy">Privacy</h2>
    <p>What Barricade keeps, what leaves your devices and how to delete it are all in the <a href="/barricade/privacy">privacy policy</a>.</p>"""

BARRICADE_PRIVACY = page(
    "barricade/privacy/index.html", "Privacy policy · Barricade",
    "What Barricade keeps on your iPhone and Mac, what leaves them and where it goes, and how to delete it.",
    "Barricade", f"""{doc("barricade", "Privacy policy",
                         "What Barricade keeps on your devices, what leaves them and where it goes, and how to delete it.",
                         PRIVACY, updated=UPDATED)}

{help_links("barricade", here="privacy")}""", cta=DOWNLOAD)

BARRICADE_SUPPORT = page(
    "barricade/support/index.html", "Support · Barricade",
    "Help with Barricade: how to reach Northlight, Barricade Plus, unlocking, and deleting your account.",
    "Barricade", f"""{doc("barricade", "Barricade support",
                         "Help with Barricade on your iPhone and Mac. If the answer isn't here, write to Northlight.",
                         SUPPORT)}

{help_links("barricade", here="support")}""", cta=DOWNLOAD)
