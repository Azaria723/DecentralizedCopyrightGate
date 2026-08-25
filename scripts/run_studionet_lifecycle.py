"""Run the synthetic FAIR_USE lifecycle; keys come only from environment."""

import hashlib
import json
import os
import sys
import urllib.request

from genlayer_py import create_account, create_client, studionet
from genlayer_py.types.transactions import TransactionStatus


ADDRESS = "0x0973e7bdAC5919BF9F8861bB41A5D83dD12f4C3B"
SCENARIO = sys.argv[1] if len(sys.argv) > 1 else "fair_use"
WORK_ID = int(sys.argv[2]) if len(sys.argv) > 2 else 0
DISPUTE_ID = int(sys.argv[3]) if len(sys.argv) > 3 else 0
WORK_HASH = hashlib.sha256(("synthetic-work-" + SCENARIO).encode()).hexdigest()
KEY = SCENARIO.replace("_", "-") + "-001"
BASE = "https://raw.githubusercontent.com/Azaria723/DecentralizedCopyrightGate/main/fixtures/" + SCENARIO
ROLES = {
    "CLAIMANT": (("ORIGINAL_WORK", "claimant-original.json"), ("OWNERSHIP", "claimant-ownership.json"), ("MARKET_HARM", "claimant-market.json")),
    "CREATOR": (("ACCUSED_WORK", "creator-accused.json"), ("USE_CONTEXT", "creator-context.json"), ("PURPOSE", "creator-purpose.json")),
}


def wait(client, tx, label):
    tx_hash = tx if isinstance(tx, str) else tx.hex()
    print(f"TX {label} {tx_hash}", flush=True)
    receipt = client.wait_for_transaction_receipt(tx, status=TransactionStatus.ACCEPTED, interval=2000, retries=90)
    print(f"ACCEPTED {label} result={receipt.get('result_name')} status={receipt.get('status_name')}", flush=True)
    return tx_hash


def packet(side):
    result = []
    for kind, filename in ROLES[side]:
        url = f"{BASE}/{filename}"
        with urllib.request.urlopen(url, timeout=30) as response:
            body = response.read()
        result.append({"kind": kind, "sha256": hashlib.sha256(body).hexdigest(), "url": url})
    return result


def manifest(side, evidence):
    canonical = json.dumps({"dispute_key": KEY, "evidence": evidence, "jurisdiction": "US_17_107", "side": side, "work_sha256": WORK_HASH}, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode()).hexdigest()


def main():
    creator = create_account(os.environ["COPYRIGHT_CREATOR_KEY"])
    claimant = create_account(os.environ["COPYRIGHT_CLAIMANT_KEY"])
    client = create_client(studionet, account=creator)
    print("CREATOR", creator.address, flush=True)
    print("CLAIMANT", claimant.address, flush=True)
    print("BEFORE", client.read_contract(ADDRESS, "get_allocation_totals"), flush=True)
    claim = packet("CLAIMANT")
    defense = packet("CREATOR")

    tx = client.write_contract(ADDRESS, "register_work", account=creator, args=["Synthetic Copyright Scenario " + SCENARIO, claim[0]["url"], WORK_HASH, "https://github.com/Azaria723/DecentralizedCopyrightGate/blob/main/LICENSE", 1000])
    wait(client, tx, "register_work")
    tx = client.write_contract(ADDRESS, "open_dispute", account=claimant, args=[WORK_ID, KEY, "US_17_107"])
    wait(client, tx, "open_dispute")
    for item in claim:
        tx = client.write_contract(ADDRESS, "attach_evidence", account=claimant, args=[DISPUTE_ID, "CLAIMANT", item["kind"], item["url"], item["sha256"]])
        wait(client, tx, "claimant_" + item["kind"].lower())
    for item in defense:
        tx = client.write_contract(ADDRESS, "attach_evidence", account=creator, args=[DISPUTE_ID, "CREATOR", item["kind"], item["url"], item["sha256"]])
        wait(client, tx, "creator_" + item["kind"].lower())
    tx = client.write_contract(ADDRESS, "seal_case", account=claimant, args=[DISPUTE_ID, "CLAIMANT", manifest("CLAIMANT", claim)])
    wait(client, tx, "seal_claimant")
    tx = client.write_contract(ADDRESS, "seal_case", account=creator, args=[DISPUTE_ID, "CREATOR", manifest("CREATOR", defense)])
    wait(client, tx, "seal_creator")
    print("SEALED", client.read_contract(ADDRESS, "get_dispute", args=[DISPUTE_ID]), flush=True)
    tx = client.write_contract(ADDRESS, "adjudicate", account=claimant, args=[DISPUTE_ID])
    wait(client, tx, "adjudicate")
    print("FINAL_WORK", client.read_contract(ADDRESS, "get_work", args=[WORK_ID]), flush=True)
    print("FINAL_DISPUTE", client.read_contract(ADDRESS, "get_dispute", args=[DISPUTE_ID]), flush=True)
    print("FINAL_TOTALS", client.read_contract(ADDRESS, "get_allocation_totals"), flush=True)


if __name__ == "__main__":
    main()
