# Chrome Web Store listing — copy & paste

## Store listing tab

**Name** (from manifest): Unslop X

**Summary** (from manifest, max 132 chars):
Removes video posts from your X / Twitter feed. No tracking, no data collected.

**Category:** Productivity → Tools  *(or "Social & Communication")*

**Language:** English

**Description:**

X has no setting to turn off video, and endless short-form clips fry your attention. Unslop X takes them out of your feed entirely.

What it does
• Hides every post that contains a video or GIF: home timeline, lists, search, profiles and replies
• Two modes: remove the whole post, or keep the text and remove only the video
• No flash: hiding is applied before X draws the page, so videos never pop in
• Any video that slips through is paused and muted

Private by design
• No tracking, no analytics, no network requests
• Your two settings stay in your browser
• Fully open source: https://github.com/deepweather/unslop-x

Note: X stores GIFs as videos, so GIFs are hidden too.

**Images:**
- Store icon (128×128): `icons/icon128.png`
- Screenshot (1280×800): `store/screenshot-1.png`
- Small promo tile (440×280): `store/promo-small.png`

**Homepage URL:** https://github.com/deepweather/unslop-x
**Support URL:** https://github.com/deepweather/unslop-x/issues

## Privacy practices tab

**Single purpose description:**
Unslop X has one purpose: removing video content from the X / Twitter website so users can browse without short-form video.

**Permission justifications:**
- `storage`: Saves the user's two settings (on/off and whether to hide the whole post or only the video).
- Host access (`x.com`, `twitter.com`, via content scripts): Needed to hide video posts on those pages. The extension does not run on any other site.

**Remote code:** No, I am not using remote code. *(All code is in the package.)*

**Data usage:** Check none of the data types. Then tick all three certifications
(not selling data, not using it for unrelated purposes, not using it for creditworthiness).

**Privacy policy URL:** https://github.com/deepweather/unslop-x/blob/main/PRIVACY.md

## Distribution tab

**Visibility:** Public
**Regions:** All regions
