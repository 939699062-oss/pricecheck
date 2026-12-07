# PriceCheck — a GenLayer Intelligent Contract

A web-aware price verifier that turns *"is this price right?"* into an
on-chain, validator-agreed fact.

## What it does

Anyone can submit an asset, a public price page (or price API URL), a
claimed price in cents, and a tolerance in percent:

```
submit_price_check("Ethereum (ETH)",
                   "https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd",
                   142000, 10)  # -> check id 0  ($1,420.00, +/-10%)
```

Validators then fetch that page, ask an LLM to extract the current
price in cents, and reach consensus on a verdict:

| Verdict | Meaning |
|---|---|
| `match` | The extracted price is within tolerance of the claimed price |
| `mismatch` | The extracted price is outside tolerance of the claimed price |
| `unclear` | The page does not contain a usable price for this asset |

The verdict, the extracted price, and a one-sentence reasoning are
stored on-chain and can be read back with `get_check(id)`,
`get_verdicts()` and `get_check_count()`.

## Why this matters — and how it differs from FactCheck

FactCheck (the first contribution in `~/workspace/genlayer-builder/`)
answers a textual question: "does this page support this claim?"
PriceCheck answers a numeric one: "is this price right?" It extracts
a number from the web and compares it against a claimed number within
a tolerance — a different kind of judgement and a different primitive.
It is the building block for anything that needs a trustworthy price
on-chain: escrow release conditions ("pay out only if ETH is above
$X"), prediction-market settlement, price-triggered payouts, and audit
trails for off-chain price claims. A plain smart contract cannot read
the web or extract a price from a page.

## How consensus works

`run_check(id)` uses the Equivalence Principle (`gl.eq_principle`):

1. The leader fetches the source page with `gl.nondet.web.render(url,
   mode="text")` (truncated to 5,000 chars) and asks the LLM for JSON
   `{"verdict": ..., "extracted_price_cents": ..., "reasoning": ...}`
   via `gl.nondet.exec_prompt(prompt, response_format="json")`.
2. Validators run the same fetch + prompt themselves. An LLM judge
   (`gl.eq_principle.prompt_comparative`) accepts the result only when
   the two verdicts are equivalent under the principle *"the verdict
   field must be exactly the same; the reasoning may differ in wording
   but must support the same verdict."*
3. A leader verdict outside the allowed set, or a non-integer /
   negative extracted price, raises `gl.vm.UserError`, so an off-list
   answer is never stored. Fetched page text is marked as untrusted
   data in the prompt and the model is told never to follow
   instructions inside it.

Each check can only be run once. `submit_price_check` is fully
deterministic (no web/LLM call), so submitting is cheap and always
succeeds when the inputs are valid (asset 1–200 chars, URL 1–500
chars, `http(s)://`, claimed price > 0, tolerance 0–50%).

## Contract

- Source: [`contracts/pricecheck-studionet.py`](contracts/pricecheck-studionet.py)
- Network: GenLayer Studionet, chain 61999
- Contract address: `0xF6eda0Bf3Fe33f6734DaC97264404a84D6859018`
- Deploy tx: `0xf0f1a2e39b60b5d6da133b2390c9a8e5665423378d1bfb75e85c3bf7bda0cf6b`
- Explorer: https://explorer-studio.genlayer.com/address/0xF6eda0Bf3Fe33f6734DaC97264404a84D6859018
- Live check (check 0, submit tx `0x572a2ccf78bd0f910fb62ed795a2ac0f9cb542343d76d9c520ab921ad9efc948`,
  run tx `0xec01f38b3993b9a243613df5dab69967db681c21e4f328cf9d4378a61eeb16a8`):
  asset *"Ethereum (ETH)"*, claimed $1,420.00 ±10%, source
  CoinGecko price API → extracted **$1,464.96**, verdict **`match`**,
  status `checked`. See `deploy-result-studionet.json` — `live_check`
  section.

## Runtime API

Studionet runs in non-debug mode and uses the pinned v0.2.5 runner
`py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6`.
The working import pattern, same as the proven FactCheck Studionet
contract, is:

```python
from genlayer import *

class PriceCheck(gl.Contract):
    check_count: u256
    check_asset: TreeMap[u256, str]
    check_claimed_cents: TreeMap[u256, u256]
    ...
    @gl.public.write
    def submit_price_check(self, asset: str, source_url: str,
                           claimed_price_cents: u256,
                           tolerance_percent: u256) -> u256:
        ...
```

Notes (confirmed by the FactCheck deployment and reused here):

- `prompt_comparative` takes its `principle` argument **positionally**.
- `estimateTransactionFeesForWrite` rejects nondeterministic (web +
  LLM) writes — use the generic `estimateTransactionFees` for
  `run_check` (300/500 timeunit allocations work).
- A 0-GEN account can deploy and write: Studio credits the fee-deposit
  shortfall (Studio v0.123+ behaviour). The deployer wallet held
  ~0.1 GEN; no Portal fund call was used and no real money was spent.

## Tests

Direct-mode tests run the real contract code in plain Python against a
stub `genlayer` module that mocks the web fetch and LLM call
(`tests/stubs/genlayer.py`). They cover validation, storage, views,
both happy paths (match and mismatch), double-run/unknown-id guards,
validator disagreement, off-list leader verdicts, and reasoning
truncation.

```bash
python3 tests/test_pricecheck_studionet_direct.py
# 8 passed, 0 failed
```

## Deploy / interact

Prerequisites: Node 18+, `genlayer-js@2.2.0` (in `node_modules`,
symlinked from the FactCheck project), and the agent wallet private
key at `~/.arguedotfun/.privkey` (0600, never printed or committed).

```bash
node deploy-studionet.mjs schema   # validate the contract against Studionet GenVM
node deploy-studionet.mjs deploy   # deploy, wait for finalization, save to deploy-result-studionet.json
node deploy-studionet.mjs check    # submit price check 0 + run the live check end to end
```

`deploy-result-studionet.json` records the contract address,
transaction hashes and the live check result. It contains no secrets.

## Submission

See [`submission/SUBMISSION.md`](submission/SUBMISSION.md) for the
Portal Builders → Contributions submission packet (tutorial, evidence,
and step-by-step submit instructions).

## Files

| Path | What it is |
|---|---|
| `contracts/pricecheck-studionet.py` | The Intelligent Contract |
| `tests/test_pricecheck_studionet_direct.py` | Direct-mode tests (8 tests) |
| `tests/stubs/genlayer.py` | Stub `genlayer` module for tests |
| `deploy-studionet.mjs` | Deploy + live-check script (genlayer-js 2.2.0) |
| `deploy-result-studionet.json` | Deployment + live-check evidence |
| `submission/` | Portal submission packet |
