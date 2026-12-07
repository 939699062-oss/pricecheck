# Portal submission packet — PriceCheck (GenLayer Builder contribution)

## USE THIS DEPLOYMENT: Studionet (chain 61999) — paste this evidence

This is the SECOND developer contribution (the first was FactCheck,
submitted 2026-12-07 00:44 UTC, Studionet contract
`0x6ac0561D96e0B08AB2a82CF4e7f0DbCe1BE58F35`). PriceCheck is a
different contract: it verifies a *numeric price* against a public
price page, not a textual claim against a web page.

### Evidence to paste in the Portal form

Add **two** evidence items (the form requires both — one
studio-contract and one explorer-contract; a single item leaves the
"Missing required evidence" banner up, as happened with FactCheck).

1. **Evidence type:** `GenLayer Studio Contract`
   **Evidence URL (paste exactly):**
   https://studio.genlayer.com/?import-contract=0xF6eda0Bf3Fe33f6734DaC97264404a84D6859018

   Note: the URL must be exactly this `?import-contract=` form. The
   plain `https://studio.genlayer.com/contracts` URL does **not** match
   the form's studio-contract pattern
   (`^https?://studio\.genlayer\.com/\?(?:[^#]*&)?import-contract=0x[0-9a-fA-F]{40}`),
   and a `studio-dev.genlayer.com` URL is rejected too.

2. **Evidence type:** `GenLayer Explorer Contract`
   **Evidence URL (paste exactly):**
   https://explorer-studio.genlayer.com/address/0xF6eda0Bf3Fe33f6734DaC97264404a84D6859018

- **Contract address (put this in the description too, so the reviewer
  can import it in Studio via "Import Contract"):**

  `0xF6eda0Bf3Fe33f6734DaC97264404a84D6859018`

- **Deploy tx:** https://explorer-studio.genlayer.com/tx/0xf0f1a2e39b60b5d6da133b2390c9a8e5665423378d1bfb75e85c3bf7bda0cf6b
- **submit_price_check tx:** https://explorer-studio.genlayer.com/tx/0x572a2ccf78bd0f910fb62ed795a2ac0f9cb542343d76d9c520ab921ad9efc948
- **run_check tx:** https://explorer-studio.genlayer.com/tx/0xec01f38b3993b9a243613df5dab69967db681c21e4f328cf9d4378a61eeb16a8

| Item | Value |
|---|---|
| Network | Studionet, chain 61999, RPC https://studio.genlayer.com/api |
| Contract | `0xF6eda0Bf3Fe33f6734DaC97264404a84D6859018` |
| Deploy tx | `0xf0f1a2e39b60b5d6da133b2390c9a8e5665423378d1bfb75e85c3bf7bda0cf6b` — FINISHED_WITH_RETURN |
| Deployer | `0x98D18249C80B2b928C8961C44d315E1470acbeE1` (Portal-linked agent wallet) |
| submit_price_check tx | `0x572a2ccf78bd0f910fb62ed795a2ac0f9cb542343d76d9c520ab921ad9efc948` — FINISHED_WITH_RETURN |
| run_check tx | `0xec01f38b3993b9a243613df5dab69967db681c21e4f328cf9d4378a61eeb16a8` — FINISHED_WITH_RETURN |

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
2. Go to **Builders → Contributions** and start a new contribution
   (category: tooling / development — an Intelligent Contract + tutorial).
3. Title: **PriceCheck — a web-aware price verifier (Intelligent Contract)**.
4. Description: paste the "What this is" and "How it works" sections
   below, plus the Studionet contract address
   `0xF6eda0Bf3Fe33f6734DaC97264404a84D6859018` and the note
   "In Studio, use Import Contract with this address to view the code".
5. Evidence: click **"+ 添加证明材料"** and add the two items above —
   first type **GenLayer Studio Contract** with the
   `?import-contract=0xF6eda0Bf3Fe33f6734DaC97264404a84D6859018` URL,
   then add a second item, type **GenLayer Explorer Contract**, with
   the explorer address URL. Both are required; with only one, the
   form keeps showing "Missing required evidence".
6. Check the reCAPTCHA, then submit. The team reviews contributions
   on a rolling basis (usually 24–72h); if they ask for changes, the
   contract source and deploy scripts are in
   `~/workspace/genlayer-builder-2/` and the contract can be redeployed
   from there.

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
