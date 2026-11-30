# Northlight Studio website

The Northlight Studio website: the studio home page and a page for each project (Mochi, Barricade, Runway, Cosmopolis, Let's Go, Parcel). See README.md for what exists. Same owner and conventions as Pulse, Let's Go and Cosmopolis.

## Stack
- Plain HTML and CSS in `site/`, no build step on Vercel. Vercel serves `site/` as-is (`vercel.json`: clean URLs, so `/barricade` is `site/barricade/index.html`).
- **The pages are generated.** Every page shares the header (the studio's name, which goes home, and tabs for Mochi, Barricade, Runway and About), icons and footer, so they're written by `tools/build_pages.py` (the pages' words) and `tools/layout.py` (the shared parts: header, footer, an app's band, "More from Northlight") and committed. A project's page comes from `project(...)` there, and its picture (a phone showing the app, or Barricade's window, in the app's own colours, always sample data and captioned so; Mochi, which is out, shows real screenshots from the app instead: its Home screen in a phone (`site/mochi/screens/home.webp`, 600 by 1300) and close-ups cut from its screens (`*-closeup.webp`), never marked Sample) and its band colours (`BANDS`) from `tools/pictures.py`. Edit pages there, run `python3 tools/build_pages.py`, and commit the result; `ci.sh` fails when `site/` is out of date. Never hand-edit the HTML in `site/`.
- One stylesheet, `site/styles.css`, in the Calm look with each app in its own light (direction B of round 3 of the website mocks): the site is centered and white, with pill tabs, and each app gets a band in its own colours with a picture of it. The home page is a short headline and one band per main app (alternating sides, each with its own button); each project page opens on its band, with the picture crossing the band's bottom edge into the page, and ends with "More from Northlight". Mochi's page, the one app with real screens, is laid out differently (round 4 of the mocks, close-ups): its words and button on the left of the band and its Home screen on the right, rising from the band's bottom edge; then "Your day at a glance" and one close-up per feature (the part of the screen that proves it, big enough to read, beside a few words, alternating sides); then a closing band with the button again (`split_hero`, `closeups` and `end_band` in `tools/layout.py`). Barricade's band wears its hazard stripe. The bands are the apps' colours in both themes; everything else follows light and dark from the system. Copy is plain and non-technical: say what an app does for the person, never how it works underneath.
- No inline scripts: the Content-Security-Policy in `vercel.json` blocks them. The one script is `site/theme.js`, the light/dark switch: it sets `data-theme` on `<html>` and remembers the choice in the browser. With no choice, the site follows the system. Dark values live twice in `styles.css` (system dark, and `data-theme="dark"`); change both. Internal links are root paths (`/barricade`).
- The public name is **Northlight** (not "Northlight Studio") everywhere on the site. Northlight is one person: never write "we", "our" or "us", and never call it a "small studio". Say "Northlight makes…" instead.
- The eye is big only in the browser tab (`eye.svg`, with PNG and `.ico` copies for browsers that want them). On the pages it stays a small mark beside the name; don't draw it large.
- Scrolling: elements marked `data-reveal` ease up into place as they arrive (`site/reveal.js`). Only what starts below the screen animates, and nothing is hidden when scripts are off or Reduce Motion is on.
- Icons: the studio's mark (header and `eye.svg`, with PNG and `.ico` copies for browsers that want them) is the eye, Pulse's original app icon, drawn as an SVG in `tools/build_pages.py`. Mochi's own icon is its current app icon, Mochi in headphones (`site/mochi/icon.png`, from the Pulse repo's `AppIcon.appiconset`). Mochi is the app the Pulse repo ships, on the App Store as Mochi: Health Coach; its page links there and shows a QR code to it (`site/mochi/app-store-qr.svg`).
- The tabs sit beside the name, and take a row of their own under 720px (scrolling sideways if they must; `site/nav.js` brings the current tab into view). Only Mochi, Barricade and Runway have tabs, for now; the other projects (Cosmopolis, Let's Go, Parcel) keep their pages but are reached from About, and their pages light up the About tab (`aria-current="true"`).
- Each project gets a folder; only the ones furthest along get a tab. Its icon is its real app icon at 400px (`site/<project>/icon.png`). The home page has a band for each of the three (Mochi, Barricade, Runway), and a quiet row under them for the rest; About lists the three and shows the rest under "Also in the works". Move a project up when it ships. Barricade's download link is `/barricade/download`, a redirect in `vercel.json` to the newest release's signed, notarized `Barricade.dmg` on GitHub (`releases/latest/download/Barricade.dmg`), so a new release needs no change here.
- The header's button follows the page: Get Mochi on Mochi, Download on Barricade, none for an app that isn't out. The footer lists every app and About.
- `tests/check_site.py` (run by `ci.sh`) checks every page's structure and metadata and that every internal link resolves.

## Rules
- **Recommend what's best, never what's easiest.** When laying out options and picking one, pick the one that's best for the product and the person using it. Effort and diff size are not reasons, and not tiebreakers either. If the best option is a big job, recommend it and say how big.
- **Weeks start Monday** if anything ever needs a calendar week.
- **MVVM-ish**: views stay dumb. Logic that can be tested lives in plain types.
- **Sample means sample.** Anything shown as a real person, place, count or listing that isn't one is marked Sample.
- Saves and network calls log on failure and surface to the user. Never fail silently.
- Small focused files.
- Never commit secrets: the App Store Connect key (`*.p8`, `asc_api_key.json`), `.env`, API keys.

## CI
`./ci.sh` is the project's whole check. This repo is **public** (Vercel's free plan only deploys an organization's repos when they're public), so `.github/workflows/ci.yml` runs it on GitHub's own `ubuntu-latest` runners, free for public repos, never on the Mac mini: anyone can open a pull request on a public repo, and a self-hosted runner would run their code on that machine. Keep it that way. Nothing secret goes in this repo.

## Deploys
Vercel project `northlight-studio` (account yasser100ali) is linked to this repo: every push to `main` deploys production at https://northlight-studio-seven.vercel.app, and pull requests get preview deployments.

## Pull requests
- **Merge it yourself.** When your PR is ready, merge it, squashed like the rest of `main`: `gh pr merge <n> --squash`. Don't hand it back to be merged. Ready means its checks finished green, it merges cleanly with `main`, and your own pass over the diff found nothing.
- **Wait for the checks in the same turn, then merge** (`gh pr checks <n> --watch --fail-fast`). A PR that starts no checks merges as soon as it's open.
- **Never merge while a check is running or red.** Red: fix it on the branch, push, wait again. A conflict with `main`: bring `main` in, push, wait again. If it won't go green, leave it open and say why.
- **One PR per task.** Follow-ups to the same ask go on the open PR's branch. Check it hasn't merged before pushing more.
- Merge as the owner, not with a workflow's `GITHUB_TOKEN`: a merge made that way starts no workflows.
- Don't merge when told to hold it or that someone wants to look first.
- Don't schedule self check-ins on a PR. Wait for its checks in the turn, merge, report the link.
