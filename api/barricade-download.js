// /barricade/download (a rewrite in vercel.json): the newest release's Barricade.dmg.
//
// The file lives on GitHub, but the browser shouldn't go through github.com to get it: a visitor
// who's signed in to GitHub can be stopped there by GitHub's own account prompts (a two-factor
// check-up, a sign-in), which have nothing to do with Barricade. So this asks github.com where the
// newest file is, from the server with no one's cookies, and sends the browser straight to GitHub's
// file host (release-assets.githubusercontent.com), which shows no pages. That address is signed
// and expires within minutes, so it's looked up on every download and never cached.

const LATEST = "https://github.com/northlight-studio/barricade-releases/releases/latest/download/Barricade.dmg";

// The file host's address: github.com's own redirects followed until they leave github.com.
async function fileAddress() {
  let url = LATEST;
  for (let hop = 0; hop < 5; hop++) {
    const response = await fetch(url, { method: "HEAD", redirect: "manual" });
    const location = response.headers.get("location");
    if (response.status < 300 || response.status >= 400 || !location) {
      throw new Error(`${url} answered ${response.status} with no redirect`);
    }
    url = new URL(location, url).href;
    if (new URL(url).hostname !== "github.com") return url;
  }
  throw new Error(`still on github.com after 5 redirects (${url})`);
}

module.exports = async (req, res) => {
  let location;
  try {
    location = await fileAddress();
  } catch (error) {
    // Still a download, just through github.com as before; logged so it shows in Vercel's logs.
    console.error("barricade download: couldn't find the file host's address:", error);
    location = LATEST;
  }
  res.statusCode = 302;
  res.setHeader("Location", location);
  res.setHeader("Cache-Control", "no-store");
  res.end();
};
