# Portal submission packet — PriceCheck (GenLayer Builder contribution)

## ✅ COMPLETE FIELD-BY-FIELD SHEET — paste these into the Portal form

> Audited end-to-end 2026-12-07 ~12:00 CST against the live contract, the
> live Portal form (frontend bundle) and the contribution-types API.
> **The form the user is filling is the PROJECT form (7 sections), not the
> simple contribution form FactCheck used.** That is why "a lot was missing":
> the old packet only covered title/description/evidence. Everything below
> is verified; character limits were counted.

### Section 01 — Identity (logo + project name)
- **Logo:** upload `submission/media-generation-pricecheck-logo-0-97f4938b-a2dc-4e69-bc3a-4d74d19f3800.webp`
  (1600×1600, 95 KB — form accepts PNG/JPEG/WebP, 128–2048 px, max 2 MB).
  It is a checkmark + price-tag + rising chart on deep violet.
- **Project name** (required, max 120 chars): `PriceCheck`

### Section 02 — One-liner (required, max 1000 chars)
`PriceCheck is a web-aware Intelligent Contract that verifies a claimed price against a live public price source, with validators reaching consensus on match, mismatch, or unclear.`

### Section 03 — Expected result (required, max 180 chars — do NOT paste the long description here)
`ETH claimed $1,420.00 ±10%; validators extracted $1,464.96 from CoinGecko; verdict match, status checked — live check #0 on Studionet.`
(134 chars — inside the limit. The long description paragraph does NOT fit
here; the form rejects anything over 180 chars in this field.)

### Section 04 — Demo video URL (labelled required; HTTPS YouTube or X post only, max 500 chars)
- The video file is ready: `submission/pricecheck-demo.mp4` — **48 s,
  1280×720, H.264, 257 KB**, 6 scenes (see `submission/DEMO_VIDEO.md` for the
  script and upload steps).
- The form does **not** accept a file upload here — only a URL. Upload the
  mp4 to YouTube (Unlisted is fine) or post it on X, then paste the link:
  - YouTube: `https://www.youtube.com/watch?v=<VIDEO_ID>`
  - X: `https://x.com/<username>/status/<POST_ID>` (direct post link, not profile)
- Do NOT paste a local path, Drive link, or the filename — the form rejects it.

### Section 05 — How it works / steps (at least 1 step; every step needs a title AND a description)
1. **Title:** `Submit a price check`
   **Description:** `Anyone calls submit_price_check(asset, source_url, claimed_price_cents, tolerance_percent). It is fully deterministic and stores the submission as pending. Example: submit_price_check("Ethereum (ETH)", "https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd", 142000, 10) — ETH claimed at $1,420.00 ±10%.`
2. **Title:** `Validators check the live web`
   **Description:** `run_check(id) makes validators fetch the source page and ask an LLM to extract the current price in cents and decide the verdict. Consensus accepts the result only when the verdict field is exactly the same across validators. A verdict outside match / mismatch / unclear, or a bad extracted price, is rejected and never stored. Each check runs once.`
3. **Title:** `Read the verdict`
   **Description:** `get_check(id) returns the asset, source, claimed and extracted prices, verdict, reasoning and status; get_verdicts() lists every check; get_check_count() counts submissions.`

### Section 06 — Verification outcome (required, max 500 chars) + deployments
- **Verification outcome** (223 chars):
  `Deployed on Studionet (61999): 0xF6eda0Bf3Fe33f6734DaC97264404a84D6859018. Check #0: ETH claimed $1,420.00 ±10%, extracted $1,464.96, verdict match. Direct-mode tests 8/8 passed. Source: github.com/939699062-oss/pricecheck.`
- **Deployment** (add one; each URL must be a valid contract-explorer URL):
  `https://explorer-studio.genlayer.com/address/0xF6eda0Bf3Fe33f6734DaC97264404a84D6859018`
  Environment: **studio** (Studionet). (For Agent Tank hackathon entries the
  deployment would have to be studio-dev; this is a plain Builders project,
  so studio is correct.)
- **Contract links (optional):** also add the Studio import link so reviewers
  can open the code in one click:
  `https://studio.genlayer.com/?import-contract=0xF6eda0Bf3Fe33f6734DaC97264404a84D6859018`

### Section 07 — Project links / socials (website is REQUIRED)
- **Website (required):** `https://github.com/939699062-oss/pricecheck`
  (new public repo, created 2026-12-07 — see "What was missing" below)
- **GitHub:** `https://github.com/939699062-oss/pricecheck`
- **X / Discord / Telegram:** optional — leave blank unless the user wants to add them.

### Tags (primary tag + up to 2 specific topics)
- **Primary tag:** the one already chosen in the form (Tooling & Development).
- **Specific topic 1:** 合约监控 (Contract Monitoring) — already selected; correct,
  PriceCheck monitors/verifies live prices for contracts.
- **Specific topic 2 (optional, up to two allowed):** 合约测试 (Contract Testing)
  — the contract ships with 8 passing direct-mode tests.

### Evidence (for the Intelligent Contracts contribution type, id 52)
The type's required groups are `[studio-contract OR github-repo]` AND
`[genlayer-explorer-contract]` — all three are now available:
1. **GenLayer Studio Contract:** `https://studio.genlayer.com/?import-contract=0xF6eda0Bf3Fe33f6734DaC97264404a84D6859018`
   (exactly this `?import-contract=` form — the plain
   `https://studio.genlayer.com/contracts` URL does NOT match the pattern
   `^https?://studio\.genlayer\.com/\?(?:[^#]*&)?import-contract=0x[0-9a-fA-F]{40}`
   and a `studio-dev.genlayer.com` URL is rejected too.)
2. **GenLayer Explorer Contract:** `https://explorer-studio.genlayer.com/address/0xF6eda0Bf3Fe33f6734DaC97264404a84D6859018`
3. **GitHub Repository (new):** `https://github.com/939699062-oss/pricecheck`

- **Contract address** (also put in the description/verification text):
  `0xF6eda0Bf3Fe33f6734DaC97264404a84D6859018`
- **Deploy tx:** https://explorer-studio.genlayer.com/tx/0xf0f1a2e39b60b5d6da133b2390c9a8e5665423378d1bfb75e85c3bf7bda0cf6b
- **submit_price_check tx:** https://explorer-studio.genlayer.com/tx/0x572a2ccf78bd0f910fb62ed795a2ac0f9cb542343d76d9c520ab921ad9efc948
- **run_check tx:** https://explorer-studio.genlayer.com/tx/0xec01f38b3993b9a243613df5dab69967db681c21e4f328cf9d4378a61eeb16a8

### reCAPTCHA
Check it before submitting (it expires — if the form complains, re-check it
and submit again immediately).

---

## What was missing (audit 2026-12-07 ~12:00 CST) — all fixed

| # | Gap in the old packet | Fix |
|---|---|---|
| 1 | **Demo video — nothing existed.** The project form has a Demo URL field (YouTube or X, HTTPS, ≤500 chars, labelled required). | Produced `submission/pricecheck-demo.mp4` (48 s, 1280×720, H.264, 257 KB) from verified on-chain facts + `submission/DEMO_VIDEO.md` (script + upload steps). The user still has to upload it to YouTube/X — Muse cannot upload to those accounts. |
| 2 | **No logo.** Section 01 needs a logo upload (PNG/JPEG/WebP, 128–2048 px, ≤2 MB). | Generated `submission/media-generation-pricecheck-logo-0-97f4938b-a2dc-4e69-bc3a-4d74d19f3800.webp` (1600×1600, 95 KB). |
| 3 | **No GitHub repo / no readable source / no website.** The form requires a website link, and contribution type 52 asks for "readable source". The old packet had no repo. | Created public repo **https://github.com/939699062-oss/pricecheck** (commit d328b28) with contract source, tests, README, deploy script and this packet. It also satisfies the github-repo evidence option. |
| 4 | **No "How it works" steps.** Section 05 requires ≥1 step, each with title + description. | Added 3 steps above (submit / validators / read verdict). |
| 5 | **No expected result / verification outcome.** Both are required, with hard limits: expected_result ≤180 chars, verification_outcome ≤500 chars. The long description the user was given does NOT fit either field. | Added both above, counted (134 and 223 chars). |
| 6 | **No deployment entry.** Section 06 needs a deployment with a valid contract-explorer URL. | Added the explorer address URL, environment studio. |
| 7 | **No website link.** Socials website is a required field in the submit check. | Website = the new GitHub repo URL. |
| 8 | **Wrong assumption in the old packet:** it described the simple Builders → Contributions form. The user is in the 7-section **Project** form (name, one-liner, expected result, demo URL, steps, verification outcome + deployments, socials). | This sheet is mapped to that form, section by section, verified against the live frontend bundle (form model + J5 validation + L5 video-URL validation). |

## Live verification (re-checked 2026-12-07 ~12:00 CST, not trusted from the packet)

- **Tests re-run:** 8 passed, 0 failed (`tests/test_pricecheck_studionet_direct.py`).
- **Explorer:** contract page `https://explorer-studio.genlayer.com/address/0xF6eda0Bf3Fe33f6734DaC97264404a84D6859018` loads (HTTP 200).
- **On-chain re-read via genlayer-js (Studionet 61999):**
  - `get_check_count()` → 1
  - `get_check(0)` → asset "Ethereum (ETH)", claimed 142000¢, extracted **146496¢**,
    reasoning "The page shows Ethereum at $1464.96, which is 146496 cents and
    within 10% of the claimed 142000 cents.", status **checked**, verdict **match**,
    submitter `0x98D18249C80B2b928C8961C44d315E1470acbeE1`, tolerance 10
  - `get_verdicts()` → `{"0": "match"}`
- **Contract source** in `contracts/pricecheck-studionet.py` matches the deployed
  code (pinned v0.2.5 runner, `from genlayer import *`, `gl.Contract`, bare
  `u256`/`TreeMap`); the same file is now also on GitHub (raw URL verified).
- **Evidence URL patterns re-verified** against the contribution-types API
  (type 52, Intelligent Contracts): studio-contract pattern and
  explorer-contract pattern both match the URLs above; required groups are
  `[studio-contract OR github-repo]` + `[genlayer-explorer-contract]`.
- **Portal submit NOT done** — needs the user's own Portal login (OKX wallet,
  in the OKX app browser). Nothing was submitted from here.

| Item | Value |
|---|---|
| Network | Studionet, chain 61999, RPC https://studio.genlayer.com/api |
| Contract | `0xF6eda0Bf3Fe33f6734DaC97264404a84D6859018` |
| Deploy tx | `0xf0f1a2e39b60b5d6da133b2390c9a8e5665423378d1bfb75e85c3bf7bda0cf6b` — FINISHED_WITH_RETURN |
| Deployer | `0x98D18249C80B2b928C8961C44d315E1470acbeE1` (Portal-linked agent wallet) |
| submit_price_check tx | `0x572a2ccf78bd0f910fb62ed795a2ac0f9cb542343d76d9c520ab921ad9efc948` — FINISHED_WITH_RETURN |
| run_check tx | `0xec01f38b3993b9a243613df5dab69967db681c21e4f328cf9d4378a61eeb16a8` — FINISHED_WITH_RETURN |
| GitHub repo | `https://github.com/939699062-oss/pricecheck` (commit d328b28) |

Live end-to-end result on Studionet (check id 0, verified on-chain via
`get_check`):

- Asset: *"Ethereum (ETH)"*
- Claimed price: *$1,420.00*, tolerance *±10%* (band $1,278–$1,562)
- Source: https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd
- Extracted price: **$1,464.96** (146,496 cents)
- **Verdict: `match`**, status `checked`
- Reasoning: *"The page shows Ethereum at $1464.96, which is 146496
  cents and within 10% of the claimed 142000 cents."*

### How to submit in the Portal (needs the user's Portal login)

1. Open https://portal.genlayer.foundation/ and sign in with the
   wallet you normally use for Portal (OKX Wallet, in the OKX app's
   built-in browser — that is where it stays connected).
2. Fill the Project form section by section using the sheet at the top of
   this file. Upload the logo, paste the one-liner, expected result and
   verification outcome exactly as written (mind the character limits),
   add the 3 steps, add the deployment (explorer URL, environment studio),
   add the demo video URL (after uploading the mp4 to YouTube or X),
   and put the GitHub repo URL as website + GitHub.
3. If submitting under the Intelligent Contracts contribution type instead,
   add the three evidence items from the Evidence section above.
4. Check the reCAPTCHA, then submit. The team reviews contributions
   on a rolling basis (usually 24–72h).

---

## What this is

**PriceCheck** is an original GenLayer Intelligent Contract that turns
*"is this price right?"* into an on-chain, validator-agreed fact. It
is a small, reusable primitive for escrow release conditions,
prediction-market settlement, price-triggered payouts, and audit
trails for off-chain price claims — things a plain smart contract
cannot do, because it cannot read the web or extract a price from a
page.

## How it differs from FactCheck (the first contribution)

FactCheck answers a textual question ("does this page support this
claim?"). PriceCheck answers a numeric one ("is this price right?").
It extracts a number from the web and compares it against a claimed
number within a tolerance — a different kind of judgement, different
inputs (asset, claimed price in cents, tolerance percent), different
verdicts (`match` / `mismatch` / `unclear` instead of `supported` /
`not_supported` / `unclear`), and a different live data source (a
price API instead of a Wikipedia article).

## How it works (tutorial)

1. **Submit a price check** — anyone calls
   `submit_price_check(asset, source_url, claimed_price_cents,
   tolerance_percent)`. This is fully deterministic (no web/LLM call),
   so it is cheap and always succeeds when the inputs are valid
   (asset 1–200 chars, URL 1–500 chars, `http(s)://`, claimed price
   > 0, tolerance 0–50%). It returns a check id and stores the
   submission as `pending`.

   ```python
   submit_price_check("Ethereum (ETH)",
                      "https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd",
                      142000, 10)  # -> 0  ($1,420.00, +/-10%)
   ```

2. **Run the check** — `run_check(id)` makes validators fetch the
   source page with `gl.nondet.web.render(url, mode="text")` and ask an
   LLM to extract the current price in cents and decide the verdict,
   via `gl.nondet.exec_prompt(prompt, response_format="json")`.
   `gl.eq_principle.prompt_comparative` accepts the result only when an
   LLM judge finds the two verdicts equivalent under the principle
   *"the verdict field must be exactly the same."* A verdict outside
   `match / mismatch / unclear`, or a non-integer / negative extracted
   price, raises `gl.vm.UserError` and is never stored. Fetched page
   text is marked as untrusted data in the prompt. Each check can only
   be run once.

3. **Read the verdict** — `get_check(id)` returns asset, source,
   submitter, claimed price, tolerance, extracted price, verdict,
   reasoning and status; `get_verdicts()` lists every check id with
   its verdict; `get_check_count()` counts submissions.

State is kept in parallel `TreeMap`s of primitives keyed by check id
— no custom storage types needed. Prices are stored as `u256` cents
(`TreeMap[u256, u256]`), verified against the Studionet schema before
deploying.

## Tests

Direct-mode tests (`../tests/test_pricecheck_studionet_direct.py`,
output in `../tests/test-output-studionet.txt`) run the real contract
code in plain Python against a stub `genlayer` module that mocks the
web fetch and LLM call. 8 tests, all passing:

```
PASS submit_and_views
PASS submit_validation
PASS run_check_match
PASS run_check_mismatch
PASS run_check_guards
PASS validator_rejects_disagreement
PASS validator_rejects_off_list_verdict
PASS reasoning_is_truncated

8 passed, 0 failed
```

## Files in this packet

| File | What it is |
|---|---|
| `../contracts/pricecheck-studionet.py` | The Studionet contract source (deploy this exact file) |
| `../deploy-result-studionet.json` | Studionet deployment + live-check evidence (addresses, tx hashes, verdict) |
| `SUBMISSION.md` | This file (tutorial + evidence + submit steps) |
| `DEMO_VIDEO.md` | Demo video script + how to get the YouTube/X URL for the form |
| `pricecheck-demo.mp4` | Demo video, 48 s, 1280×720 (upload to YouTube or X first) |
| `demo-frames/slide*.png` | The 6 slides the demo video is built from |
| `media-generation-pricecheck-logo-*.webp` | Project logo, 1600×1600 (upload in section 01) |
| `../README.md` | Full project README, incl. the runtime API notes |
| `../tests/test_pricecheck_studionet_direct.py` | Direct-mode tests (8 tests) |
| `../tests/test-output-studionet.txt` | Studionet test run output |
| `../deploy-studionet.mjs` | Deploy + live-check script (genlayer-js 2.2.0) |

## Notes for the reviewer

- **Use the Studionet deployment** (top of this file). It uses the
  pinned v0.2.5 runner and was verified live on Studionet chain 61999.
- The contract was built on the same proven pattern as FactCheck
  (the first contribution): same runner, same `from genlayer import *`
  / `gl.Contract` / bare `u256` / `TreeMap` layout, same
  `prompt_comparative` consensus with the principle passed
  positionally. Only the judgement is new: numeric price extraction
  and tolerance comparison.
- No real funds were used. The deployer wallet held ~0.1 GEN; Studio
  credited the fee-deposit shortfall, as documented for Studio v0.123+.
  No Portal fund call was used.
