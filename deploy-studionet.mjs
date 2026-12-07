/* Deploy + interact with PriceCheck on GenLayer Studionet (chain 61999).
 *
 * Usage:
 *   node deploy-studionet.mjs schema    - validate the contract code, print its schema
 *   node deploy-studionet.mjs deploy    - deploy, wait for finalization, save result
 *   node deploy-studionet.mjs check     - submit a price check + run the live check end-to-end
 *   node deploy-studionet.mjs all       - schema + deploy + check
 *
 * The agent wallet private key is read from ~/.arguedotfun/.privkey and is
 * NEVER printed or written to any output file. Only the public address,
 * transaction hashes and contract address are recorded.
 * Results are written to deploy-result-studionet.json (no secrets in it).
 */

import { readFileSync, writeFileSync, existsSync } from "node:fs";
import { homedir } from "node:os";
import { createClient, createAccount } from "genlayer-js";
import { studionet } from "genlayer-js/chains";
import { ExecutionResult } from "genlayer-js/types";

const WALLET_ADDRESS = "0x98D18249C80B2b928C8961C44d315E1470acbeE1";
const CONTRACT_PATH = new URL("./contracts/pricecheck-studionet.py", import.meta.url);
const RESULT_PATH = new URL("./deploy-result-studionet.json", import.meta.url);

// Live check: ETH price from CoinGecko's public price API. Claimed
// $1,420.00 with a 10% tolerance (band $1,278-$1,562) — comfortably
// around the price at deploy time (~$1,421-$1,469), so the expected
// verdict is "match" as long as the validators can extract the price.
const ASSET = "Ethereum (ETH)";
const SOURCE_URL =
  "https://api.coingecko.com/api/v3/simple/price?ids=ethereum&vs_currencies=usd";
const CLAIMED_CENTS = 142000n;
const TOLERANCE = 10n;

function loadAccount() {
  const raw = readFileSync(`${homedir()}/.arguedotfun/.privkey`, "utf8").trim();
  const key = raw.startsWith("0x") ? raw : `0x${raw}`;
  const account = createAccount(key);
  if (account.address.toLowerCase() !== WALLET_ADDRESS.toLowerCase()) {
    throw new Error(`private key does not match expected wallet ${WALLET_ADDRESS}`);
  }
  return account;
}

function loadResult() {
  if (existsSync(RESULT_PATH)) {
    return JSON.parse(readFileSync(RESULT_PATH, "utf8"));
  }
  return { network: "studionet", chain_id: 61999, wallet: WALLET_ADDRESS };
}

function saveResult(result) {
  writeFileSync(RESULT_PATH, JSON.stringify(result, null, 2) + "\n");
}

function feesFor(estimate) {
  return {
    distribution: estimate.distribution,
    ...(estimate.messageAllocations
      ? { messageAllocations: estimate.messageAllocations }
      : {}),
    feeValue: estimate.feeValue,
  };
}

async function waitFinal(client, hash, label) {
  console.log(`[${label}] waiting for finalization of ${hash} ...`);
  const receipt = await client.waitForFinalization({
    hash,
    interval: 10000,
    retries: 180,
  });
  const ok =
    receipt.txExecutionResultName === ExecutionResult.FINISHED_WITH_RETURN;
  console.log(
    `[${label}] execution: ${receipt.txExecutionResultName} (success=${ok})`,
  );
  return { receipt, ok };
}

async function main() {
  const step = process.argv[2] || "all";
  const account = loadAccount();
  console.log("wallet:", account.address);
  const client = createClient({ chain: studionet, account });
  const result = loadResult();
  const code = readFileSync(CONTRACT_PATH);

  if (step === "schema" || step === "all") {
    console.log("[schema] requesting contract schema for code ...");
    const schema = await client.getContractSchemaForCode(code);
    console.log("[schema] OK");
    console.log(JSON.stringify(schema, null, 2).slice(0, 4000));
    result.schema_checked_at = new Date().toISOString();
    saveResult(result);
  }

  if (step === "deploy" || step === "all") {
    console.log("[deploy] estimating fees ...");
    const estimate = await client.estimateTransactionFees({
      leaderTimeunitsAllocation: 100n,
      validatorTimeunitsAllocation: 200n,
    });
    console.log("[deploy] fee estimate feeValue =", String(estimate.feeValue));
    console.log("[deploy] sending deploy transaction ...");
    const hash = await client.deployContract({
      account,
      code,
      args: [],
      fees: feesFor(estimate),
    });
    console.log("[deploy] tx hash:", hash);
    result.deploy_tx_hash = hash;
    saveResult(result);
    const { receipt, ok } = await waitFinal(client, hash, "deploy");
    const address =
      receipt?.data?.contract_address || receipt?.contract_address || null;
    console.log("[deploy] contract address:", address);
    console.log("[deploy] receipt keys:", Object.keys(receipt || {}));
    result.deploy_receipt = {
      tx_execution_result: receipt.txExecutionResultName,
      contract_address: address,
      success: ok,
    };
    result.contract_address = address;
    saveResult(result);
    if (!ok || !address) {
      console.log("[deploy] FULL RECEIPT:", JSON.stringify(receipt, null, 2).slice(0, 6000));
      throw new Error("deployment did not finalize with a successful execution result");
    }
  }

  if (step === "check" || step === "all") {
    const address = result.contract_address;
    if (!address) throw new Error("no contract address recorded; deploy first");
    console.log("[check] contract:", address);

    const countBefore = await client.readContract({
      address,
      functionName: "get_check_count",
      args: [],
    });
    console.log("[check] check count before:", String(countBefore));

    console.log("[check] estimating submit_price_check fees ...");
    const estSubmit = await client.estimateTransactionFeesForWrite({
      account,
      address,
      functionName: "submit_price_check",
      args: [ASSET, SOURCE_URL, CLAIMED_CENTS, TOLERANCE],
    });
    const submitHash = await client.writeContract({
      account,
      address,
      functionName: "submit_price_check",
      args: [ASSET, SOURCE_URL, CLAIMED_CENTS, TOLERANCE],
      fees: feesFor(estSubmit),
    });
    console.log("[check] submit_price_check tx:", submitHash);
    result.submit_tx_hash = submitHash;
    saveResult(result);
    const submit = await waitFinal(client, submitHash, "submit_price_check");
    result.submit_success = submit.ok;
    if (!submit.ok) {
      console.log("[check] submit receipt:", JSON.stringify(submit.receipt, null, 2).slice(0, 4000));
      throw new Error("submit_price_check did not execute successfully");
    }
    const checkId = Number(countBefore);
    console.log("[check] new check id:", checkId);

    // NOTE: estimateTransactionFeesForWrite (sim_estimateTransactionFees)
    // rejects run_check with "Missing or invalid parameters" — the
    // simulator cannot estimate a nondeterministic (web + LLM) write.
    // Use the generic fee estimate instead, with larger timeunit
    // allocations for the LLM round (both within the 30..600 bound).
    console.log("[check] estimating run_check fees (generic estimate) ...");
    const estRun = await client.estimateTransactionFees({
      leaderTimeunitsAllocation: 300n,
      validatorTimeunitsAllocation: 500n,
    });
    const runHash = await client.writeContract({
      account,
      address,
      functionName: "run_check",
      args: [BigInt(checkId)],
      fees: feesFor(estRun),
    });
    console.log("[check] run_check tx:", runHash);
    result.run_check_tx_hash = runHash;
    saveResult(result);
    const run = await waitFinal(client, runHash, "run_check");
    result.run_check_success = run.ok;
    result.run_check_execution = run.receipt.txExecutionResultName;
    if (!run.ok) {
      console.log("[check] run receipt:", JSON.stringify(run.receipt, null, 2).slice(0, 6000));
      throw new Error("run_check did not execute successfully (may be undetermined)");
    }

    const verdict = await client.readContract({
      address,
      functionName: "get_check",
      args: [checkId],
    });
    console.log("[check] get_check result:", JSON.stringify(verdict, null, 2));
    const verdicts = await client.readContract({
      address,
      functionName: "get_verdicts",
      args: [],
    });
    console.log("[check] get_verdicts:", JSON.stringify(verdicts));
    result.live_check = {
      check_id: checkId,
      asset: ASSET,
      source_url: SOURCE_URL,
      claimed_price_cents: Number(CLAIMED_CENTS),
      tolerance_percent: Number(TOLERANCE),
      verdict,
      verdicts,
    };
    saveResult(result);
  }

  console.log("DONE. Result saved to deploy-result-studionet.json (no secrets).");
}

main().catch((err) => {
  console.error("ERROR:", err && err.message ? err.message : err);
  if (err && err.stack) console.error(String(err.stack).slice(0, 3000));
  process.exit(1);
});
