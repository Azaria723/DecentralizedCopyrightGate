# Studionet E2E Verification Template

Contract: [`0x0973e7bdAC5919BF9F8861bB41A5D83dD12f4C3B`](https://explorer-studio.genlayer.com/address/0x0973e7bdAC5919BF9F8861bB41A5D83dD12f4C3B)

Status: deployment/source parity verified; dispute scenarios **NOT RUN**.

| ID | Scenario | Expected | Transaction | Consensus | Authoritative readback | Gate |
|---|---|---|---|---|---|---|
| E2E-00 | Deployed/local source parity | Equal SHA-256 and bytes | Contract Explorer page | Read-only RPC | Exact 19,298-byte match; SHA-256 `6b71a201080d3e989abc61b612002f1fd4cb2f859460862d29b74d32314d7ff5` | **PASS** |
| E2E-01 | Transformative classroom commentary | `FAIR_USE`, allocation `CREATOR` | NOT RUN | NOT RUN | NOT RUN | **NOT RUN** |
| E2E-02 | Commercial near-total copy | `INFRINGEMENT`, allocation `CLAIMANT` | NOT RUN | NOT RUN | NOT RUN | **NOT RUN** |
| E2E-03 | Claimant standing cannot be verified | `INSUFFICIENT_EVIDENCE`, allocation `HELD` | NOT RUN | NOT RUN | NOT RUN | **NOT RUN** |
| E2E-04 | Unauthorized side writes evidence | Contract error, state unchanged | NOT RUN | NOT RUN | NOT RUN | **NOT RUN** |
| E2E-05 | Duplicate evidence role | Contract error, state unchanged | NOT RUN | NOT RUN | NOT RUN | **NOT RUN** |
| E2E-06 | Manifest mismatch | Contract error, side unsealed | NOT RUN | NOT RUN | NOT RUN | **NOT RUN** |
| E2E-07 | Adjudicate before bilateral seal | Contract error, state unchanged | NOT RUN | NOT RUN | NOT RUN | **NOT RUN** |

**E2E COMPLETION GATE: PARTIAL.** Deployment parity passes; no adjudication scenario has run yet.
