# Demo video — PriceCheck

## The video file (already made)

`pricecheck-demo.mp4` — **48 seconds, 1280×720, H.264 (MP4), 257 KB, no audio.**
Slides built only from verified on-chain facts (contract address, tx hashes,
live check #0 result re-read from Studionet on 2026-12-07). It is a scripted
walkthrough, not a screen recording — every number on screen was read live
from the contract with `get_check(0)`.

Frames: `demo-frames/slide1.png` … `slide6.png` (source slides, same folder).

## What the video shows (48 s, 6 scenes × 8 s)

| # | Time | On screen | Narration (if you re-record with voice) |
|---|---|---|---|
| 1 | 0:00–0:08 | PriceCheck — a web-aware price verifier. Intelligent Contract on GenLayer Studionet. | "PriceCheck is a web-aware price verifier, an Intelligent Contract on GenLayer." |
| 2 | 0:08–0:16 | 1 · Submit a price check. `submit_price_check(...)`, ETH, claimed $1,420.00 ±10%, CoinGecko API. | "Anyone submits an asset, a price source, a claimed price and a tolerance. Here, Ethereum, claimed at 1,420 dollars, plus or minus ten percent." |
| 3 | 0:16–0:24 | 2 · Validators check the live web. Fetch the page, LLM extracts the price, consensus must match exactly. | "Validators fetch the live page, an LLM extracts the current price, and consensus decides." |
| 4 | 0:24–0:32 | 3 · The live result, check #0. Claimed $1,420.00, extracted $1,464.96, band $1,278–$1,562. **VERDICT: MATCH, status checked.** | "Live on Studionet, check zero: claimed 1,420, extracted 1,464.96 — inside the band. Verdict: match." |
| 5 | 0:32–0:40 | Try it yourself: Studio import link + contract address, explorer link. | "Try it in Studio with the import link, or view the contract on the explorer." |
| 6 | 0:40–0:48 | Uses: escrow release, prediction markets, price-triggered payouts, audit trails. Built, tested 8/8, deployed live. | "PriceCheck powers escrow release, prediction markets, and price-triggered payouts." |

## What the Portal form accepts (verified in the frontend bundle)

- Field: **演示链接（YouTube 或 X）· 必填 — "Demo URL (YouTube or X) · required"**
- Accepts **only** one of these, HTTPS, **≤ 500 characters**:
  - a YouTube video URL — `youtube.com` / `www.youtube.com` / `m.youtube.com`
    `/watch?v=VIDEO_ID`, or `/embed/`, `/live/`, `/shorts/` + ID, or `youtu.be/VIDEO_ID`
  - an X post URL — `x.com/{user}/status/{id}` (also `twitter.com`,
    `mobile.twitter.com`, `/i/web/status/{id}`); a profile link does NOT work,
    it must be the direct post link
- A local `.mp4` file, a Google Drive link, or any other URL is **rejected**
  ("请输入 YouTube 视频或 X 帖子的 HTTPS 链接。"). The form has no file-upload
  button for the demo video — it is a URL field only.
- The field is labelled required in the form. It is hard-required for
  Agent Tank hackathon entries; for a plain Builders project submission the
  submit check only validates the URL *if filled*, but the label says
  required, so fill it.

## How to get the URL to paste (2 minutes, user does this on their phone)

The video file lives in this workspace; Muse cannot upload to YouTube or X
for you. Pick one:

**Option A — YouTube (recommended):**
1. Open YouTube on your phone → `+` → Upload a video → pick
   `pricecheck-demo.mp4` (ask Muse for the file if you need it sent to you).
2. Title: `PriceCheck — a web-aware price verifier on GenLayer`.
3. Visibility: **Unlisted** is fine (reviewers can open the link).
4. After upload, copy the link — it looks like
   `https://www.youtube.com/watch?v=XXXXXXXXXXX` — and paste it in the
   Demo URL field.

**Option B — X:**
1. Post a new post from your X account with the video attached
   (`pricecheck-demo.mp4`) and a line of text, e.g.
   "PriceCheck: a web-aware GenLayer Intelligent Contract that verifies a
   claimed price against a live source. Live check: ETH claimed $1,420,
   extracted $1,464.96 — verdict match."
2. Open that post, copy its link — `https://x.com/xxiieuo7/status/1234567890`
   — and paste it in the Demo URL field. It must be the post link, not
   your profile link.

## Field value for the form

Paste exactly one of these (after uploading):
- YouTube: `https://www.youtube.com/watch?v=<VIDEO_ID>`
- X: `https://x.com/<username>/status/<POST_ID>`

Do NOT paste a local path, a Drive link, or the `pricecheck-demo.mp4`
filename — the form will reject it.
