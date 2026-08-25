# Studionet E2E Verification

Contract: [`0x0973e7bdAC5919BF9F8861bB41A5D83dD12f4C3B`](https://explorer-studio.genlayer.com/address/0x0973e7bdAC5919BF9F8861bB41A5D83dD12f4C3B)

Status: deployment/source parity and three synthetic adjudication scenarios verified on 2026-08-25.

| ID | Scenario | Expected | Transaction | Consensus | Authoritative readback | Gate |
|---|---|---|---|---|---|---|
| E2E-00 | Deployed/local source parity | Equal SHA-256 and bytes | Contract Explorer page | Read-only RPC | Exact 19,298-byte match; SHA-256 `6b71a201080d3e989abc61b612002f1fd4cb2f859460862d29b74d32314d7ff5` | **PASS** |
| E2E-01 | Transformative nonprofit classroom commentary; two brief interrupted excerpts | `FAIR_USE`, allocation `CREATOR` | Register [`0x2e4a…e1d9`](https://explorer-studio.genlayer.com/tx/0x2e4aef5e68eee9d09fcb3edcec6be48d1eac33649e5c4c9a8d38863b3892e1d9); open [`0x4229…cfe6`](https://explorer-studio.genlayer.com/tx/0x42294d562197cda5ed04a23eb2b7281bf04a5594c70b31a2e0745ef3aecfcfe6); claimant seal [`0xcf4c…e000`](https://explorer-studio.genlayer.com/tx/0xcf4c118fb795e625a50db842d84cc8906c8a1a4103bd62c01802a83ba3c0e000); creator seal [`0xb81d…acb1`](https://explorer-studio.genlayer.com/tx/0xb81d270e3f9ef951399bd0e37fa641e4aeb4388dd47f58b95d45190753a9acb1); adjudicate [`0x9169…930a`](https://explorer-studio.genlayer.com/tx/0x916980668f4d738fdcfc1768210518c0b1f11c6f66aac2c03c4162ddd1c2930a) | All retained calls `ACCEPTED`, `MAJORITY_AGREE`; adjudication confidence `HIGH`, standing `VERIFIED` | Work 0 `ALLOCATED_CREATOR`; dispute 0 `DECIDED`, factors creator/claimant/creator/creator; creator total 1000 | **PASS** |
| E2E-02 | Commercial, non-transformative redistribution of 2340/2400 seconds into the same market | `INFRINGEMENT`, allocation `CLAIMANT` | Register [`0xbd95…b9d8`](https://explorer-studio.genlayer.com/tx/0xbd95974751b175bd2803f542e33e684f47005df6f60e6669208a5560ce91b9d8); open [`0xe62f…5292`](https://explorer-studio.genlayer.com/tx/0xe62f7c4e0c693455ad9a034746cafdd89c2fe7fdfbaf31499f13a55ac9c65292); claimant seal [`0x3341…c815`](https://explorer-studio.genlayer.com/tx/0x3341b89e6557bc9d88abe29092e8790e560272f99d1bfdd77efbaad95c2ac815); creator seal [`0x47f4…0e86`](https://explorer-studio.genlayer.com/tx/0x47f4fb503517280387e170f32e72a6a5c533b1caa0d914d12c1ce6ee1fa90e86); adjudicate [`0x66ef…3b81`](https://explorer-studio.genlayer.com/tx/0x66efbfe81651e7a302dc043d729c8ea86a7a32ba2f7415b94ba4647302853b81) | `ACCEPTED`, `MAJORITY_AGREE`; confidence `HIGH`, standing `VERIFIED` | Work 1 `ALLOCATED_CLAIMANT`; dispute 1 factors all `CLAIMANT`; claimant total 1000 | **PASS** |
| E2E-03 | Anonymous claimant supplies no chain of title, registry reference, or verifiable original | `INSUFFICIENT_EVIDENCE`, allocation `HELD` | Register [`0x35e3…72d2`](https://explorer-studio.genlayer.com/tx/0x35e3f01ea225cfaf6bd7a474655fb20fb5c7bd10adb17d8ab854083d53fa72d2); open [`0xb873…9fc3`](https://explorer-studio.genlayer.com/tx/0xb8734beeba2b3a7149e7402dd90c7744f6116382d759a41fd9dac762ba7c9fc3); claimant seal [`0x1c5b…e8f0`](https://explorer-studio.genlayer.com/tx/0x1c5b99ee0f7d6be1d6bd406b0a1ec9c0510293da3e35bee154971f15dfede8f0); creator seal [`0x20bd…2106`](https://explorer-studio.genlayer.com/tx/0x20bd7bb1f901f32fcafd17bc15d02dc10790ba358a0c448c0e96a10ee6a82106); adjudicate [`0x8f2f…601f`](https://explorer-studio.genlayer.com/tx/0x8f2fd79991aa031578788226808316e33ef65f160e070a89964c7c049300601f) | `ACCEPTED`, `MAJORITY_AGREE`; standing `NOT_VERIFIED`, confidence `LOW` | Work 2 remains `ACTIVE`; dispute 2 `DECIDED`, allocation `HELD`; held total 1000 | **PASS** |
| E2E-04 | Unauthorized side writes evidence | Contract error, state unchanged | NOT RUN | NOT RUN | NOT RUN | **NOT RUN** |
| E2E-05 | Duplicate evidence role | Contract error, state unchanged | NOT RUN | NOT RUN | NOT RUN | **NOT RUN** |
| E2E-06 | Manifest mismatch | Contract error, side unsealed | NOT RUN | NOT RUN | NOT RUN | **NOT RUN** |
| E2E-07 | Adjudicate before bilateral seal | Contract error, state unchanged | NOT RUN | NOT RUN | NOT RUN | **NOT RUN** |

## Evidence integrity

All 18 evidence files are synthetic JSON committed in this repository and fetched from pinned repository paths through `raw.githubusercontent.com`. Each body was SHA-256 committed before its write transaction. Every dispute reached `SEALED` only after three role-bound claimant records and three role-bound creator records passed manifest verification.

## Final allocation readback

`{"claimant":1000,"creator":1000,"held":1000}`

**E2E COMPLETION GATE: PARTIAL.** Deployment parity and the three primary adjudication outcomes pass. Authorization, duplicate-role, manifest-mismatch, and premature-adjudication negative paths remain `NOT RUN` on Studionet and are not presented as on-chain proof.
