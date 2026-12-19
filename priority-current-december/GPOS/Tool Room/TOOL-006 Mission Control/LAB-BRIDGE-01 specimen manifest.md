# LAB-BRIDGE-01 — Reproduction package (specimen)

Preserve the specimen, not the workspace. Archived lab source is
labelled NOT FOR PRODUCTION REUSE. Mission: INTERSTELLAR MISSION 001,
Work Card 01. Owner GO 2026-12-08. Executed 2026-12-08, fake clock
T0 = 2026-12-08T00:00:00Z, Python 3.12.3, standard library only,
offline, in-memory store, no network, no database, no credentials.

## Results
- L1-L11: 11/11 PASS (64 cases)
- Mutation checks: 13/13 DETECTED
- Blocking defects: none. FREEZE-02 candidates F-01-F-04 pending Owner decision.
- L11 end-to-end: P1 acked (committed_at + acked_at) with P2 inserted atomically;
  P2 committed without P3, then acked; A10 reconciled; thread closed; no third packet.

## File hashes (SHA-256)
- reproduction_package/Bridge_FREEZE-01_Exact_Specification_2026-12-08.md: 66bd0da88373aeba15354624c90e074c1c3e1141694ddfed9b12150542cc3c71
- reproduction_package/LAB-BRIDGE-01_Preparation_2026-12-08.md: bb74b3d5da8c91e6dda3923b352d376943771e92a8947260ce619783c4802143
- reproduction_package/README.md: 806fc7f3f3b420c3d216af031166f8f3346702484f1d4cb3d9ae683c3072545f
- reproduction_package/defect_register.md: 12ceb5df77c06c04e665dbf76ac1ce35002e41005f0aed0e854174ccbbca2bee
- reproduction_package/receipts/L1.json: 0b4ab287ae9fe6e9dc27e1e8382239626b5dd9892a261c9671a13b48f42eab94
- reproduction_package/receipts/L10.json: 01ed34cd83dcffe8b04786a098062c3c608fcdd0bba8c9db9eda1788947e81f4
- reproduction_package/receipts/L11.json: 9fcf6f997594f3a5923466c3e8bd75a56c5dac3d20bb5e8583336fc7a34cf484
- reproduction_package/receipts/L2.json: d28033d3528f1ae1280b951a095cac051f91ec364fadc630875ced53e2835471
- reproduction_package/receipts/L3.json: 586475b9b9be6cfc6eb30dedd0cd264e89b1eb8d7302217d8f62c195a8c96430
- reproduction_package/receipts/L4.json: 598c38501ebbab026cd638a2fdce6aa5db160445c8078ff8698ca47568228d28
- reproduction_package/receipts/L5.json: dbd208948e064db803b425d3ab943fa7ad65f00dde1c639ca56892b0e5ed1a0e
- reproduction_package/receipts/L6.json: aeec7d09ca4241fdcce9c2a2355de2364a801c02f1130b029662c3ca16baabff
- reproduction_package/receipts/L7.json: 8f22eda0b5e65e74b849a141fea86eacd089d8cf5191d1e0eef165bbf5c1efe8
- reproduction_package/receipts/L8.json: 8e38c3bbb8df53880843ff41fbd8d81dd4cde2027199a65bcfb2c39cba3c58a6
- reproduction_package/receipts/L9.json: e7df68de456e44e9767b0e93aa99ed6cd42e96d3a0d6a80b66ab211aa713ea51
- reproduction_package/receipts/SUMMARY.json: 3d7cc9e9aeded2c90653d87a4103c3cf092e026eb79a5821a63e777d84576388
- reproduction_package/mutation_results/L10_no_turn_cap.json: 081764297e146daeee4239f4e489c3b506efce5a8ed459a00e8e3b5a7816ad5e
- reproduction_package/mutation_results/L11_no_p1_ack.json: a2796d022c5cefb89d91ef26d2957245e9cbc19a9ab9c169cc31c7963120bbfe
- reproduction_package/mutation_results/L1_no_hash_check.json: 13d6afd3ef227c1b4755cc82639f551b87e82a07d9998f38cc258e76f412ec5c
- reproduction_package/mutation_results/L2_no_addressed_party_check.json: b2a8fd944c30527b4dc889c3b593fb0b5c8b603d90acc1da908d84490ede3b27
- reproduction_package/mutation_results/L2_no_conflict_check.json: c78e0ed63982704e399c74bcd2f298fbeeb5afaba5005f76cf9713435015185c
- reproduction_package/mutation_results/L3_no_fencing_check.json: 23c116ebdc724968bad846a6baa74222a03db760cae7684deef066a4152ef351
- reproduction_package/mutation_results/L3_no_lease_check.json: cfcd5cba5cd59179c9f4ed03fe5846be488d6bc0f082e719b851fbf05375e931
- reproduction_package/mutation_results/L4_no_ack_idempotency.json: f631b6df2947832425988b28f866fdad70951bc10ea3a4503dff43592a7d6291
- reproduction_package/mutation_results/L5_a08_skip.json: de88aaa0a8af1cf57cb8865ce4f0fb59d9258344b6cbccb414cf40e5cd0c4121
- reproduction_package/mutation_results/L6_no_latch_check.json: 114efb651836d987f7f077e8afad01d0e77a262fefe410e3ebc03477d5835753
- reproduction_package/mutation_results/L7_no_prohibited_check.json: d6dfeb8f0ab8cb42d5a71ee07acd4578430955b34cb5cd22be3ed91a151be8c8
- reproduction_package/mutation_results/L8_trace_selected_only.json: 79c58ebdad025d54beb0f8008a5f4affe52d8174575929b626c05ae5f9e4bc2a
- reproduction_package/mutation_results/L9_no_reconcile_before_act.json: ae86618f8ba94b48de783e57061520ff9a3429035c163792b1bb31e3d5d01614
- reproduction_package/source/README.md: 806fc7f3f3b420c3d216af031166f8f3346702484f1d4cb3d9ae683c3072545f
- reproduction_package/source/bridge_ref.py: 774f11023efa6322e79791ddaff8211db6dc8146411d4841e467125f067b4df8
- reproduction_package/source/defect_register.md: 12ceb5df77c06c04e665dbf76ac1ce35002e41005f0aed0e854174ccbbca2bee
- reproduction_package/source/fixtures.json: 62acce8553e90dd34905cd7e6acc117c26a1dba76591e9703409f0dc57797d35
- reproduction_package/source/run_lab.py: 53fbf88b10454d7ef5d270815c45da3ca4b84f138e74f67f366bc434213e87e5
- reproduction_package/source/test_lab_bridge_01.py: bdfb35811c8e6be8514d2ffb3a6ac3e1127fead6d26f12d9b3076acfcbaacb33

## Frozen references
- FREEZE-01 spec SHA-256: 66bd0da88373aeba15354624c90e074c1c3e1141694ddfed9b12150542cc3c71
- P1 content SHA-256: c182ceaf0dc63a8e16cb6f46c5619d72c7d4665d4c34afd3dfaf5063ddf18881 (197 chars, 199 bytes)
- Mission: SHUTTLE_EXPRESS_TEST_001, thread test-thread-001, scope SHUTTLE_EXPRESS_TEST, schema bridge-envelope-1, max_turns 6, TTL 7 days, route bridge-test-001 -> synthetic-echo
