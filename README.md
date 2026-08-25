# DecentralizedCopyrightGate

A contract-only GenLayer jury for bilateral copyright and fair-use royalty disputes. It applies a disclosed platform policy based on the four factors in U.S. 17 U.S.C. §107, verifies content-addressed HTTPS evidence from both parties, and allocates royalty units to the creator, claimant, or a held-review bucket.

This project intentionally has no frontend and performs no external GEN transfers. The royalty allocation ledger makes the adjudication consequential while avoiding claims that Studionet delivered funds when deferred outbound messages are unsupported or fail.

## Deployment

- Network: GenLayer Studionet
- Contract: `0x0973e7bdAC5919BF9F8861bB41A5D83dD12f4C3B`
- Verified deployed/local source SHA-256: `6b71a201080d3e989abc61b612002f1fd4cb2f859460862d29b74d32314d7ff5`
- Source parity: exact byte match, 19,298 bytes (verified 2026-08-25)

## Legal scope

The output is a platform escrow-allocation decision, not a court judgment or legal advice. Fair use is fact-specific, has no automatic percentage threshold, and differs from copyright exceptions in other jurisdictions. The only supported policy identifier is `US_17_107`.

## Lifecycle

1. Owner allowlists an HTTPS evidence host.
2. Creator registers a synthetic/test work and royalty units.
3. Claimant opens a dispute.
4. Claimant attaches `ORIGINAL_WORK`, `OWNERSHIP`, and `MARKET_HARM`.
5. Creator attaches `ACCUSED_WORK`, `USE_CONTEXT`, and `PURPOSE`.
6. Each party independently seals its canonical manifest.
7. Anyone calls `adjudicate`; validators verify all body hashes and evaluate standing plus four factors.
8. `FAIR_USE` allocates to creator, `INFRINGEMENT` to verified claimant, and insufficient/low-confidence evidence remains held.

## Local verification

```powershell
$env:PYTHONUTF8='1'
genvm-lint check contracts/DecentralizedCopyrightGate.py
genvm-lint typecheck contracts/DecentralizedCopyrightGate.py
python -m pytest -q
python scripts/run_e2e.py
python scripts/build_evidence.py fixtures/fair_use Azaria723/DecentralizedCopyrightGate fair-use-001
```

Deployment and exact source parity are verified. Three synthetic bilateral disputes completed on Studionet with `MAJORITY_AGREE`: `FAIR_USE → CREATOR`, `INFRINGEMENT → CLAIMANT`, and `INSUFFICIENT_EVIDENCE → HELD`. Final allocation totals are creator `1000`, claimant `1000`, held `1000`. See the verification matrix for transaction links and exact readbacks.

See [contract.md](contract.md) for the threat model and [verification/studionet-e2e.md](verification/studionet-e2e.md) for the honest post-deployment evidence template.
