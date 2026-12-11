<p align="center">
  <img src="icons/icon128.png" width="96" alt="Unslop X icon">
</p>

<h1 align="center">Unslop X</h1>

<p align="center">
  A tiny browser extension that removes video posts from your X / Twitter feed.<br>
  Works in Chrome, Dia, Arc, Brave, Edge — any Chromium browser.
</p>

<p align="center"><img src="store/screenshot-1.png" width="720" alt="Before and after: video posts removed from the X feed"></p>

---

X has no setting to turn off video, and short-form video fries your brain. Unslop X takes it out of your feed entirely.

## Features

- **Hides every post with a video or GIF** across home, lists, search, profiles and replies
- **Two modes:** remove the *whole post*, or keep the text and remove *only the video*
- **No flash:** hiding runs before X draws the page, so videos never pop in
- **Silences anything that slips through:** any remaining video is paused and muted
- **Private:** no tracking, no network requests, no data leaves your browser. ~80 lines of code you can read in two minutes.

## Install

The extension isn't on the Chrome Web Store yet, so you install it from source (takes 30 seconds):

1. **Download** this repo: click **Code → Download ZIP** and unzip it, or run
   `git clone https://github.com/deepweather/unslop-x.git`
2. Open your browser's extensions page: `chrome://extensions` (also works in Dia, Arc, Brave, Edge).
3. Turn on **Developer mode** (top right).
4. Click **Load unpacked** and select the unzipped folder.
5. Reload any open x.com tabs.

> **Tip (macOS):** in the folder picker, press <kbd>⌘</kbd> <kbd>⇧</kbd> <kbd>G</kbd> and paste the folder path.

## Usage

Click the extension icon in the toolbar:

| Setting | What it does |
| --- | --- |
| **Hide videos** | Turns the extension on or off |
| **Whole post** | Removes video posts from the feed entirely (default) |
| **Only video** | Keeps the post's text, removes just the video player |

Changes apply instantly, without reloading the page.

## How it works

| File | Role |
| --- | --- |
| [`content.css`](content.css) | Uses CSS `:has()` to hide any post containing a `<video>` or X's video player elements |
| [`content.js`](content.js) | Applies your settings and pauses/mutes any video as a backstop |
| [`popup.html`](popup.html) / [`popup.js`](popup.js) | The settings popup |

Settings are saved with `chrome.storage.sync`, so they follow your browser profile.

### Permissions

- `storage`: saves your two settings.
- Runs only on `x.com` and `twitter.com`.

## Known limitations

- X stores GIFs as videos, so GIFs are hidden too.
- Opening a link directly to a video post shows an empty page in *Whole post* mode. Switch to *Only video* to read it.
- X changes its page markup from time to time. If videos start showing up again, the selectors in `content.css` need updating. Please [open an issue](https://github.com/deepweather/unslop-x/issues).

## Building for the Chrome Web Store

```sh
./scripts/package.sh                  # -> dist/unslop-x-<version>.zip
python3 scripts/make_icons.py icons   # regenerate icons (needs Pillow)
python3 scripts/store_images.py .     # regenerate store images (needs Pillow, macOS fonts)
```

Listing text, permission justifications and privacy answers are in [`store/LISTING.md`](store/LISTING.md).

## Contributing

Issues and PRs are welcome. Keep it small, dependency-free and private.

## License

[MIT](LICENSE)
