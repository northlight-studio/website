# Northlight Studio website

The Northlight Studio website: the studio home page and a page for each project.

| Page | File |
|---|---|
| Home, `/` | `site/index.html` |
| Barricade, `/barricade` | `site/barricade/index.html` (for Mac, and for iPhone on the App Store as Barricade: Block Apps & Sites) |
| Barricade download, `/barricade/download` | `api/barricade-download.js`: sends the browser straight to the newest release's `Barricade.dmg` on GitHub's file host, never through a github.com page |
| Barricade privacy policy, `/barricade/privacy` | `site/barricade/privacy/index.html` (App Store Connect links here) |
| Barricade support, `/barricade/support` | `site/barricade/support/index.html` (App Store Connect links here) |
| Mochi, `/mochi` | `site/mochi/index.html` (on the App Store as Mochi: Health Coach; `/pulse` redirects here) |
| Runway, `/runway` | `site/runway/index.html` (on the App Store as Runway: Financial Health) |
| Cosmopolis, `/cosmopolis` | `site/cosmopolis/index.html` (in the works; `/lyceum` redirects here, no tab: linked from About) |
| Let's Go, `/lets-go` | `site/lets-go/index.html` (in the works, no tab: linked from About) |
| Parcel, `/parcel` | `site/parcel/index.html` (in the works, no tab: linked from About) |
| About, `/about` | `site/about/index.html` |

The look is the Calm look with each app in its own light (direction B of round 3 of the website mocks):
white pages, and a band in each app's own colours with a picture of it. The pages share a header with tabs,
so they're generated: `tools/build_pages.py` has each page's words, `tools/layout.py` the shared parts (header,
footer, bands). Edit them there, run `python3 tools/build_pages.py`, and commit `site/`. The picture of each app
(a smart block in Barricade, a phone for each iPhone app) and its band colours are in `tools/pictures.py`, always with
sample data, except Mochi's, which are real screenshots from the app (`site/mochi/screens/`).

## Develop

Plain HTML and CSS, no build step. To preview:

```bash
python3 -m http.server 8000 --directory site
```

Vercel serves `site/` as configured in `vercel.json`, with clean URLs (`/barricade` serves
`site/barricade/index.html`) and security headers.

`./ci.sh` runs every check, exactly as CI does on the Mac mini for each pull request and push to
`main`.

Started with `new-project` from [northlight-studio/dev-tools](https://github.com/northlight-studio/dev-tools).
