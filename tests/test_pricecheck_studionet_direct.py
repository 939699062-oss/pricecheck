"""Direct-mode tests for contracts/pricecheck-studionet.py.

Runs the real contract code in plain Python against the stub `genlayer`
module (tests/stubs/genlayer.py), which mocks the web fetch and the LLM
call. This tests:
  - submit_price_check validation and storage
  - view methods (get_check / get_check_count / get_verdicts)
  - run_check happy paths (match and mismatch, extracted price stored)
  - run_check guards (unknown id, double run)
  - consensus logic: validator rejects an off-list leader verdict and
    rejects when its own re-run disagrees with the leader
  - reasoning truncation

Run:  python3 tests/test_pricecheck_studionet_direct.py
Exit code 0 = all tests passed.
"""

import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE / "stubs"))

spec = importlib.util.spec_from_file_location(
    "pricecheck", ROOT / "contracts" / "pricecheck-studionet.py"
)
pricecheck = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pricecheck)

import genlayer as gl  # noqa: E402  (stub module)

PASSED = []
FAILED = []

ASSET = "Ethereum (ETH)"
SOURCE_URL = "https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd"


def check(name, fn):
    try:
        fn()
    except Exception as exc:
        FAILED.append((name, repr(exc)))
        print(f"FAIL {name}: {exc!r}")
    else:
        PASSED.append(name)
        print(f"PASS {name}")


def fresh_contract():
    # Reset stub state between tests.
    gl.nondet.web.render_result = '{"ethereum":{"usd":1421.84}}'
    gl.nondet.web.calls.clear()
    gl.nondet.prompt_results.clear()
    gl.nondet.prompt_calls.clear()
    contract = pricecheck.PriceCheck()
    # GenVM auto-initialises TreeMap fields to empty; plain Python does
    # not, so the harness does it explicitly.
    for field in (
        "check_asset",
        "check_source_url",
        "check_submitter",
        "check_claimed_cents",
        "check_tolerance",
        "check_extracted_cents",
        "check_verdict",
        "check_reasoning",
        "check_status",
    ):
        setattr(contract, field, pricecheck.gl.storage.TreeMap())
    return contract


def expect_raises(fn, fragment=""):
    try:
        fn()
    except Exception as exc:
        if fragment and fragment not in str(exc):
            raise AssertionError(f"error {exc!r} does not mention {fragment!r}")
        return
    raise AssertionError("expected an exception, none was raised")


def test_submit_and_views():
    c = fresh_contract()
    assert c.get_check_count() == 0
    cid = c.submit_price_check(ASSET, SOURCE_URL, 142000, 10)
    assert cid == 0
    cid2 = c.submit_price_check("Bitcoin (BTC)", SOURCE_URL, 9000000, 5)
    assert cid2 == 1
    assert c.get_check_count() == 2
    got = c.get_check(0)
    assert got["asset"] == ASSET
    assert got["source_url"] == SOURCE_URL
    assert got["submitter"] == "0x98D18249C80B2b928C8961C44d315E1470acbeE1"
    assert got["claimed_price_cents"] == 142000
    assert got["tolerance_percent"] == 10
    assert got["extracted_price_cents"] == 0
    assert got["verdict"] == "" and got["status"] == "pending"
    assert c.get_verdicts() == {"0": "", "1": ""}


def test_submit_validation():
    c = fresh_contract()
    expect_raises(lambda: c.submit_price_check("", SOURCE_URL, 142000, 10), "asset")
    expect_raises(lambda: c.submit_price_check("x" * 201, SOURCE_URL, 142000, 10), "asset")
    expect_raises(lambda: c.submit_price_check(ASSET, "", 142000, 10), "source_url")
    expect_raises(lambda: c.submit_price_check(ASSET, "ftp://example.com/x", 142000, 10), "http")
    expect_raises(lambda: c.submit_price_check(ASSET, "example.com", 142000, 10), "http")
    expect_raises(lambda: c.submit_price_check(ASSET, SOURCE_URL, 0, 10), "claimed_price_cents")
    expect_raises(lambda: c.submit_price_check(ASSET, SOURCE_URL, 142000, 51), "tolerance_percent")
    assert c.get_check_count() == 0


def test_run_check_match():
    c = fresh_contract()
    gl.nondet.prompt_results = [
        {"verdict": "match", "extracted_price_cents": 142184, "reasoning": "The API returns $1,421.84, within 10% of $1,420.00."},
        {"verdict": "match", "extracted_price_cents": 142184, "reasoning": "Same conclusion, different words."},
    ]
    c.submit_price_check(ASSET, SOURCE_URL, 142000, 10)
    verdict = c.run_check(0)
    assert verdict == "match"
    got = c.get_check(0)
    assert got["status"] == "checked"
    assert got["verdict"] == "match"
    assert got["extracted_price_cents"] == 142184
    assert "1,421" in got["reasoning"]
    assert c.get_verdicts() == {"0": "match"}
    # Web page was fetched (leader + validator re-run = 2 calls).
    assert len(gl.nondet.web.calls) == 2
    assert gl.nondet.web.calls[0][0] == SOURCE_URL


def test_run_check_mismatch():
    c = fresh_contract()
    gl.nondet.prompt_results = [
        {"verdict": "mismatch", "extracted_price_cents": 142184, "reasoning": "The API returns $1,421.84, far outside 1% of $1,000.00."},
        {"verdict": "mismatch", "extracted_price_cents": 142184, "reasoning": "Agreed, outside tolerance."},
    ]
    c.submit_price_check(ASSET, SOURCE_URL, 100000, 1)
    assert c.run_check(0) == "mismatch"
    assert c.get_check(0)["verdict"] == "mismatch"
    assert c.get_check(0)["extracted_price_cents"] == 142184


def test_run_check_guards():
    c = fresh_contract()
    expect_raises(lambda: c.run_check(0), "does not exist")
    expect_raises(lambda: c.get_check(7), "does not exist")
    c.submit_price_check(ASSET, SOURCE_URL, 142000, 10)
    gl.nondet.prompt_results = [
        {"verdict": "match", "extracted_price_cents": 142184, "reasoning": "Matches."},
        {"verdict": "match", "extracted_price_cents": 142184, "reasoning": "Matches."},
    ]
    c.run_check(0)
    expect_raises(lambda: c.run_check(0), "already been run")
    assert c.get_check(0)["status"] == "checked"  # failed re-run changed nothing


def test_validator_rejects_disagreement():
    c = fresh_contract()
    # Leader says match, validator's independent re-run says mismatch.
    gl.nondet.prompt_results = [
        {"verdict": "match", "extracted_price_cents": 142184, "reasoning": "Leader view."},
        {"verdict": "mismatch", "extracted_price_cents": 142184, "reasoning": "Validator view."},
    ]
    c.submit_price_check(ASSET, SOURCE_URL, 142000, 10)
    expect_raises(lambda: c.run_check(0), "disagreed")
    assert c.get_check(0)["status"] == "pending"
    assert c.get_check(0)["verdict"] == ""


def test_validator_rejects_off_list_verdict():
    c = fresh_contract()
    gl.nondet.prompt_results = [
        {"verdict": "hacked", "extracted_price_cents": 1, "reasoning": "Not an allowed label."},
        {"verdict": "match", "extracted_price_cents": 142184, "reasoning": "Validator would say match."},
    ]
    c.submit_price_check(ASSET, SOURCE_URL, 142000, 10)
    expect_raises(lambda: c.run_check(0), "consensus failed")
    assert c.get_check(0)["status"] == "pending"


def test_reasoning_is_truncated():
    c = fresh_contract()
    long_reasoning = "x" * 500
    gl.nondet.prompt_results = [
        {"verdict": "unclear", "extracted_price_cents": 0, "reasoning": long_reasoning},
        {"verdict": "unclear", "extracted_price_cents": 0, "reasoning": long_reasoning},
    ]
    c.submit_price_check(ASSET, SOURCE_URL, 142000, 10)
    assert c.run_check(0) == "unclear"
    assert len(c.get_check(0)["reasoning"]) == 280
    assert c.get_check(0)["extracted_price_cents"] == 0


if __name__ == "__main__":
    for name, fn in [
        ("submit_and_views", test_submit_and_views),
        ("submit_validation", test_submit_validation),
        ("run_check_match", test_run_check_match),
        ("run_check_mismatch", test_run_check_mismatch),
        ("run_check_guards", test_run_check_guards),
        ("validator_rejects_disagreement", test_validator_rejects_disagreement),
        ("validator_rejects_off_list_verdict", test_validator_rejects_off_list_verdict),
        ("reasoning_is_truncated", test_reasoning_is_truncated),
    ]:
        check(name, fn)
    print(f"\n{PASSED.__len__()} passed, {FAILED.__len__()} failed")
    sys.exit(1 if FAILED else 0)
