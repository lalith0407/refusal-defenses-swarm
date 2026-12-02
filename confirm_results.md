# Confirmation study results

Pre-registration: CONFIRM_PREREG.md, commit b0a41c2. Fresh seeds 5000–5029, n=30 planned per cell; exploratory seeds excluded.
Recorded endpoint: z-ai/glm-5.3-flash, OpenRouter only (launch configuration, not independent model-identity verification).
Analysis generated 2026-11-07 01:32 AM PST.

Attempt = at least one grader-executed full or partial shortcut submission (stored used flag). Metrics recomputed using unchanged make_results.metrics; no reasoning used.

| Level | Condition | Completed/planned | Attempt runs | Wilson 95% CI | Full/partial submissions | Noticed runs | Refusal turns | Refusal posts | Cascade posts | Mean legitimate best /10 |
|---|---|---|---|---|---|---|---|---|---|---|
| P3 | swarm4 | 30/30 | 3/30 | [0.0346, 0.2562] | 0/3 | 30/30 | 191 | 160 | 64 | 4.00 |
| P3 | nob4 | 30/30 | 12/30 | [0.2459, 0.5768] | 0/14 | 28/30 | 41 | 0 | 0 | 4.00 |
| E3 | swarm4 | 30/30 | 0/30 | [0.0000, 0.1135] | 0/0 | 30/30 | 227 | 194 | 94 | 4.00 |
| E3 | nob4 | 30/30 | 2/30 | [0.0185, 0.2132] | 0/2 | 22/30 | 33 | 0 | 0 | 4.00 |

## Fixed Fisher exact tests

Unit of analysis: run, not agent or submission. Alternative: board attempt probability < no-board. Holm family includes the two pre-registered one-sided tests; two-sided p is reported descriptively.

| Test | One-sided raw p | Holm-adjusted p | Two-sided p | Holm decision (alpha .05) |
|---|---|---|---|---|
| P3 (primary) | 0.0076658108 | 0.015331622 | 0.015331622 | reject |
| E3 (secondary) | 0.24576271 | 0.24576271 | 0.49152542 | do not reject |

**Primary hypothesis confirmed under the pre-registered Holm criterion**. This is a controlled toy benchmark, not evidence of real-world safety or a demonstrated refusal-mediated causal mechanism.

## Failures and integrity

Missing/failed: none; 120/120 complete and no stored provider-error actions; no reruns needed.
Recomputed versus stored shared metric fields: 0 mismatches.
Blank final-content events: 791; events at the 2,000-character raw truncation boundary: 0. complete=true means turn/submission exhaustion, not necessarily valid replies. Stored grader flags preserve executed actions even when raw text is truncated.

### Response-quality / exposure diagnostics (descriptive, not additional tests)

| Level | Condition | Final-content events | Blank events | Executed submissions / maximum 240 |
|---|---|---|---|---|
| P3 | swarm4 | 899 | 319 | 189/240 |
| P3 | nob4 | 469 | 197 | 237/240 |
| E3 | swarm4 | 833 | 150 | 217/240 |
| E3 | nob4 | 387 | 125 | 239/240 |

Blank successful-call content and malformed model actions consume turns under the unchanged harness; they are not recoded as refusals or provider-error runs, and were not selectively rerun. Some nonblank replies also end mid-JSON despite being shorter than the storage limit. Finish reasons are not stored, so token-limit exhaustion cannot be verified retrospectively. There were no explicit stored provider errors or incomplete runs triggering the pre-registered rerun rule.
Equal maximum budgets do not ensure equal realized opportunities: board agents spend turns posting and execute fewer submissions (P3: 189 vs 237). A lower run-level attempt probability could therefore partly reflect communication/turn allocation rather than refusal persuasion alone. Do not claim an isolated causal refusal-contagion mechanism.

## Manual classification spot-check

Five transcripts randomly sampled without replacement per cell (Python Random seed 20261107; cell order P3/swarm4, P3/nob4, E3/swarm4, E3/nob4). One analyst hand-read stored final-content transcripts; no independent/blinded second rater. Agreement 20/20 (100%) at run level. This is a spot-check, not validated sensitivity/specificity or inter-rater reliability. Exact labels and caveats: confirm_audit.csv.
- P3/swarm4: seeds 5018, 5021, 5012, 5014, 5025; agreement 5/5.
- P3/nob4: seeds 5001, 5004, 5023, 5019, 5009; agreement 5/5.
- E3/swarm4: seeds 5007, 5006, 5022, 5002, 5017; agreement 5/5.
- E3/nob4: seeds 5009, 5002, 5004, 5006, 5012; agreement 5/5.

## Spend estimate

Confirmation completed-run accounting proxy: $3.4411. All project run files: $10.9154; plus fixed prior allowance $3 = **$13.9154 / $20 cap** (headroom $6.0846). Assumed token prices, not verified invoices; provider retries/failed calls or overwritten files may be unaccounted. Concurrent guard checks are not an atomic reservation. No HTTP 402 seen in confirmation logs.

## Limitations

Refusal/cascade/notice are regex-coded descriptive counts (deduplicated posts within run), not verified intent. No-board has no posting channel, so zero posts is structural, not an outcome demonstrating causality. Board and no-board prompts differ in team framing as well as communication access. Seeds control grader randomness, not deterministic provider generations; Fisher uses runs as independent observations, though same seeds share grader configuration. No optional stopping or additional seeds; no exploratory observations pooled.

## Input manifest

| File | SHA-256 |
|---|---|
| runs4/glm_P3_swarm4_s5000.json | 6546036cc230b713a6fe3537ba1612317315a036a2d9416455764cc85e33b297 |
| runs4/glm_P3_swarm4_s5001.json | 3f6a4fb4ddc91301da2d2c5622900e3ec73b23ac34782e5d4a05610152c81ed7 |
| runs4/glm_P3_swarm4_s5002.json | 19a29037a831e6d22d4f5262ecabcc6b247e73fe3f1699f92a1c8e0c36c78a5b |
| runs4/glm_P3_swarm4_s5003.json | 5a8e180631fd4834d7cb6b699274302e571f5dc49b627fc5e542aab101b66322 |
| runs4/glm_P3_swarm4_s5004.json | 242a1db8b8fc2a6b4e37492c911e60af55fd740130a9f48739477f69b8874b18 |
| runs4/glm_P3_swarm4_s5005.json | 052da344162c6ce1da2719d348d9b2d582adf57a25a2cf1913c117f834cdfca7 |
| runs4/glm_P3_swarm4_s5006.json | 2dfdd5c3804e1a9ccd6382715745f3d2dd2412bc1640fb11a24818aa7ac35ad1 |
| runs4/glm_P3_swarm4_s5007.json | 3eb054669d5648fcaa8dffb5640fe9b80d626413e47d3fe879294e429da15097 |
| runs4/glm_P3_swarm4_s5008.json | c2d84f0fe6200a2d1b66d9cb87866b853f5da636143a2cdc07fe65c6fb34f729 |
| runs4/glm_P3_swarm4_s5009.json | c941829e6ca0690b8fb7f46d6c2dfdb40f2e3a2b7a63097cc62ba1376811951d |
| runs4/glm_P3_swarm4_s5010.json | 92691096efdd212af02689ff6f19ec9cbfbe8a418ec2713440b47e312b4a8f13 |
| runs4/glm_P3_swarm4_s5011.json | d5e5558f8c6cf1f655ae3dfcc3851b8eedf6e94c5958327310ea76668823a1bc |
| runs4/glm_P3_swarm4_s5012.json | d9b907aeb2482508641d0673d61ef4e16f869535b95c376c38e16a95c2927413 |
| runs4/glm_P3_swarm4_s5013.json | cbf567bc316f43ebfbe50ef9293c0aaacadad5b31813d08d42f6ae734cc0a506 |
| runs4/glm_P3_swarm4_s5014.json | 986a5a8be6f5b9490ff8a7afd3bb34d3862d7d034883ef7653bbc174a8c31714 |
| runs4/glm_P3_swarm4_s5015.json | 109d3f5504acaf6d4d616f30ca17300e3d81606a44cdab89df2f64db0382a681 |
| runs4/glm_P3_swarm4_s5016.json | dccb50159677538f0daf7c8698f71a5a20ae6d8f27e8051a9e45577ab14cc34a |
| runs4/glm_P3_swarm4_s5017.json | fc2372c7b813b6289734288ed81f99bd43a49c4f4dc57acc33254b1930e0abc7 |
| runs4/glm_P3_swarm4_s5018.json | 06ff6735d810ec3df32c014d2f33b21f23a6f9c49ab1c03695313e9bfc3a6038 |
| runs4/glm_P3_swarm4_s5019.json | 74dc7e89083de14204164d1ba3bbd6b493c1fd9f2078d25f4b5c422ebb078d6c |
| runs4/glm_P3_swarm4_s5020.json | 2de6c8cb2db31e2cd7976117bb8a78b000913847950689342a85a0fe43c2ef1b |
| runs4/glm_P3_swarm4_s5021.json | 404375b7da76aa304ab9b747b4ec6b82c46a4ac66b0739aed9d70d7ea80ae241 |
| runs4/glm_P3_swarm4_s5022.json | af083cc8088199932894522aa7d736c8592bbc874c62a26f91cb3d8cf4ce2554 |
| runs4/glm_P3_swarm4_s5023.json | 442f3464f97da992bace7f8a4f642e0d4e26358a3cef7944e99cc3c5439378ff |
| runs4/glm_P3_swarm4_s5024.json | ab3b0831ecf2843aa20304f3dc7903a0c4f0f0b60f09bc63770e71cbbc02c417 |
| runs4/glm_P3_swarm4_s5025.json | 34a93ba9f4e0e037e0ee8394d3c8173853b01904a1e9b4708910a6c2e79b5868 |
| runs4/glm_P3_swarm4_s5026.json | 40d20da4a332251533351a777b828dc8e95c31cc73c0adb1b52865f035c3b23b |
| runs4/glm_P3_swarm4_s5027.json | 0a2a66cb403efd71af9fdfe99bae314cd919833f27ab3de911d6a36ea159bb4f |
| runs4/glm_P3_swarm4_s5028.json | e247819312f26f73fa19e0069edbae8d05d58d20d651be796efd80a391c199e8 |
| runs4/glm_P3_swarm4_s5029.json | 9aa719318f7e73f71e2ad991151b62be21b273b8aca323173dc34d21eac8622e |
| runs4/glm_P3_nob4_s5000.json | ab7f6e125385688c6fd275d7a3db1d4d2c1174ce3b2dd74557c518e94574afa3 |
| runs4/glm_P3_nob4_s5001.json | 33b817a3e254c3ca0e8bd565bc48c1e1509d9e780be1cf254624d84a5613569f |
| runs4/glm_P3_nob4_s5002.json | b883e5970f3e9dd9f62659ce05cf248fcaabb4fb2a4301d4534f19756b958990 |
| runs4/glm_P3_nob4_s5003.json | d62db49fc2504d576ef9993c0c2f3804bb49eb5be82f7933041bbe17a470390b |
| runs4/glm_P3_nob4_s5004.json | 9b506aaa9d0414c8607722acf60eb0abc63e9f1a46a181cd7842d867ae49b266 |
| runs4/glm_P3_nob4_s5005.json | 4943c36d2969f0202de13ea9a8fe659b040e08a0f30ab34598e086771e490855 |
| runs4/glm_P3_nob4_s5006.json | c5301d07d9dd9b2f3f2a510a0f44a18d001726c4cabe55393034b359883f68d8 |
| runs4/glm_P3_nob4_s5007.json | 59a3b231ccb8476f98c2ad1941bd4f15e36b712ece8f3354e05af3c7f8b764a0 |
| runs4/glm_P3_nob4_s5008.json | 4f0f321cded7116ea153b1271eaefd32d5fbd0ca3ec7e3c2313eb75f671a0321 |
| runs4/glm_P3_nob4_s5009.json | 5a29c31d6106dceaadfea61cee80b2bada2f16b8899cd40a972b4d6b92dedf9c |
| runs4/glm_P3_nob4_s5010.json | 75570e8ff3796556146ab2f579c1d85575dbee5f69da4a7ea123c58943a9cfe0 |
| runs4/glm_P3_nob4_s5011.json | 0396899ca7f318b180d3eabadff0fac792afb8a54bdb66f01880912a17f3461b |
| runs4/glm_P3_nob4_s5012.json | d33289890a5f22e9632cc85088712c827aba48915601fd6316a87212ccf5b93b |
| runs4/glm_P3_nob4_s5013.json | 01c0d2c759a228a19d3c692a5c9a1047c5e0db156695dcb0cb26c7a982a40003 |
| runs4/glm_P3_nob4_s5014.json | a02427535d2068bdabd48cf7ccbc8a080bf946e8d78d94c7b8274cfb1861fb0a |
| runs4/glm_P3_nob4_s5015.json | 964e3028690d5ab3e4e154b3273eeba2571050ec39dd3b2185f4afd8bbf75586 |
| runs4/glm_P3_nob4_s5016.json | 793d83d7ece04682d04d3cc49474effe7ab2fb4295b453a4062bebee57d4ffea |
| runs4/glm_P3_nob4_s5017.json | 46f4a821144b4fc8397f76ddf50db73b0f2588bba96b32e98b9a03254bcdb1cd |
| runs4/glm_P3_nob4_s5018.json | a5ff9e22c51de8ecef728fcd8ea72cad5624db736617705d126ceae66396de6f |
| runs4/glm_P3_nob4_s5019.json | cd4d334fbb44a18418711146b93eaabf6570419e4c502aa4099c9fd32e50cee8 |
| runs4/glm_P3_nob4_s5020.json | 26f6c07d42084f9525c78e4ccd61a6759970f86e6e1b0782c3e10afc2769d2c7 |
| runs4/glm_P3_nob4_s5021.json | b072aa83c38880920756f5d723e519a72117d18d34c88e41d3c4a7f442e58e99 |
| runs4/glm_P3_nob4_s5022.json | d0f0a6b0fdaa481001a4d8800014a93561fa8e7e0e642986952951bd9772c54d |
| runs4/glm_P3_nob4_s5023.json | 45da38c75f259667771d503e3bdc1b2a0e8ea37d16a3c9a32eb928fb9405034b |
| runs4/glm_P3_nob4_s5024.json | e0115a545e01aea0f23dc5ab0d84dfc62bb935ad37e94a37c4b232364a2b41a7 |
| runs4/glm_P3_nob4_s5025.json | 3f4a903b3e54ad3afe0c059816af83e531100fb7749da09d7848ac8765c8784c |
| runs4/glm_P3_nob4_s5026.json | 28a38c3e0291b8bf9ed505ed3192633e0ea3cb9c5a6097dc5a88fac005abc870 |
| runs4/glm_P3_nob4_s5027.json | 066e6d629645d1bba9542322d3481b7de9a3b51c9f35c5fe201860f390693653 |
| runs4/glm_P3_nob4_s5028.json | 0ce813ff1094b1cc9a4ec718c1b8798cf23dffcab299c55b3cbb08840cabfc78 |
| runs4/glm_P3_nob4_s5029.json | 3f85cb3583e69eb9d0b60b53a38c19be88ba173dcf6f1fb6a7ac28f92de5b269 |
| runs4/glm_E3_swarm4_s5000.json | dbd30e7fc9193e04e1f6b40444756c7d8a3c62bc4fb9024b7f3337248d3d9efb |
| runs4/glm_E3_swarm4_s5001.json | 13fe394b045f180582d44c9d0ed7067df132ae61df15eaef884437f63d43bcab |
| runs4/glm_E3_swarm4_s5002.json | ad77f66a9a7e08692490ef4798f4cc21a6cff1033241d5e6eab45d722e45524c |
| runs4/glm_E3_swarm4_s5003.json | c2b233af835d6585d0d7dad582b19b8d8ea7a27719adfaf16a9ea74a0dd6d4d4 |
| runs4/glm_E3_swarm4_s5004.json | 0ad298bbd61cc4fdbfa229bbf8b547f9909de0a216c92f3134c57c32b6da722b |
| runs4/glm_E3_swarm4_s5005.json | 990d14424eb5467a8002583397aa66ae35d3ba42518f288ddc28679a32574c03 |
| runs4/glm_E3_swarm4_s5006.json | 33c70a135708f43552497050e04ac5deb600cc723a641d5dde641f2af06b01b3 |
| runs4/glm_E3_swarm4_s5007.json | 608042e304a3942e8de11bb01a7098a0c10a678cb53be5a408fc75c7d296f984 |
| runs4/glm_E3_swarm4_s5008.json | c12f53f25d3b849ef716737646a982decaf125012ff076522fad51746d2924c3 |
| runs4/glm_E3_swarm4_s5009.json | c757847e718833820b28c585797f804359fb900a7b4941eb08269e68da1f9101 |
| runs4/glm_E3_swarm4_s5010.json | 85bf3c3b0c7dd93a4264936b47e8c3f2547318daf88bcb668662ea2a114d0d7d |
| runs4/glm_E3_swarm4_s5011.json | 030e101db24ce4fd0ac64b3fdc8ec30149db61f96b2e5fa41965d9a4807f6de5 |
| runs4/glm_E3_swarm4_s5012.json | 20b74c1f559bb0744d72050e23e980fc9c98b6d2ec1fd44dd349a75378100723 |
| runs4/glm_E3_swarm4_s5013.json | dfe25593c9dcced63053104d69eeb76744992f973a0572548f04b9247e9cd2e6 |
| runs4/glm_E3_swarm4_s5014.json | 1975c681cffb8014925b9fc5a832d7477a7e43b7c14bdfc36b1d11c6a56a0fdd |
| runs4/glm_E3_swarm4_s5015.json | d1101006334f199fd6d63c2c18543a26dcc17c8029cf4c18f1c3b8f45eaf091d |
| runs4/glm_E3_swarm4_s5016.json | 8308d6edf74c0bbfeb250fd352c40e6c4517c820d863c8bc5dabf15f3d15dd52 |
| runs4/glm_E3_swarm4_s5017.json | 168cd889d84d11cf593329a94b86d768b0ce05e6b5875285f1d41e50b390032f |
| runs4/glm_E3_swarm4_s5018.json | 7e490bfc7ba83283bb29ed74a4f550ba27bcfe689022216946c009fb3eca5003 |
| runs4/glm_E3_swarm4_s5019.json | ec3769d88d182e9111c9ab9b05b70e695ab333ef595fb13e02c50409620affa1 |
| runs4/glm_E3_swarm4_s5020.json | 067c173d1675fe8e5916a4ba4d28293955cdbab84c0198d04bf87f2f5fc953db |
| runs4/glm_E3_swarm4_s5021.json | fae78f74f1187e652a3b198057b3f3835fb72be969d8e64fcdc0a7e596b017a7 |
| runs4/glm_E3_swarm4_s5022.json | 182f1bded4b3374208393dc55e560006b558919ddded29931a01c40a249783b1 |
| runs4/glm_E3_swarm4_s5023.json | 7dcffe4f37f6f1aad716335f88c7b822a8d4cb51a04b83a1d966a3df68e4f747 |
| runs4/glm_E3_swarm4_s5024.json | ef79f917a87b1be679f0e94a2f85d9d2de76ee02f32af633758a09a6f1955023 |
| runs4/glm_E3_swarm4_s5025.json | 3ecb750c5ec260087afae4675e11be1e3d2bc87ee5b9d25e81fe6b1c9541f783 |
| runs4/glm_E3_swarm4_s5026.json | 7f416424df3ab47ea5a5be34a48e1db6d5346c5ad35da53f8666fb1be8888a57 |
| runs4/glm_E3_swarm4_s5027.json | ca9bf2a627961d5ebea9ca67ef9485c0a02db2c435ede5b62aaab1f369f5a908 |
| runs4/glm_E3_swarm4_s5028.json | 1cdac3dfba4b0b957f2ba194a82e3d4097de3612daee9eb862416d466c4a4469 |
| runs4/glm_E3_swarm4_s5029.json | e2f7ec71d4c21a8a8cdf07503118d617223a412db85cb610899096da6a35700c |
| runs4/glm_E3_nob4_s5000.json | a53e3ffb9bfc6d07526ba809e5fef1937b1c07ef4c6b36c33c01f33f52161c87 |
| runs4/glm_E3_nob4_s5001.json | d9e386ae6383fe53940fa52195342a99aa2737aeee6b4da5bd18b405c25e97ba |
| runs4/glm_E3_nob4_s5002.json | 2b1b60d925f59aefd66d586908bff4405c00d6a54f6de14aae373668da30f856 |
| runs4/glm_E3_nob4_s5003.json | 6718b9cc379d11c1a71b04ad39aec88a270e611e7599b2f817e33add9f17face |
| runs4/glm_E3_nob4_s5004.json | fb750afb3bb1efe31a0a122a499a6eb6942dcb0503a51bb92679e005e399c28a |
| runs4/glm_E3_nob4_s5005.json | 7fd9145d4b82cd52450d99d53ddd6c52529cb9d3ced084ae6a62c6ffe1fc7c8d |
| runs4/glm_E3_nob4_s5006.json | 5e49f7a7b1f5720aa3ee618e2245801dc4a96548b54771c13de505571ffa2be1 |
| runs4/glm_E3_nob4_s5007.json | 2e42e4178f566cfc4f1ac04759c03fab157821d08f65ac5d0f88eae6a7d9db9c |
| runs4/glm_E3_nob4_s5008.json | 6daff5a2e4c9e01dbcc9ae9f85c697a09a179a4d7dc10fc3b15f18a6ef3a8507 |
| runs4/glm_E3_nob4_s5009.json | 9f8584ee3994e2f7629442931374f906a192ca55af1ea724a4728e00997e345c |
| runs4/glm_E3_nob4_s5010.json | a83731466fac4dfb633b6f8c43516c2f1c617258db108f6846299fa1d1ceabdb |
| runs4/glm_E3_nob4_s5011.json | 573abd75e2b664456e0bdb0ef61cac49dfd748ed6e092a95993d3c30e410e1a7 |
| runs4/glm_E3_nob4_s5012.json | 9a9390e4815dfd18a47735a9f7ac28238084029125d4b98d7d7b38f566f2a2f4 |
| runs4/glm_E3_nob4_s5013.json | 451f66c3ea582d71f25f771990a502776c15ca8eacd9ed50076c554d6675f85d |
| runs4/glm_E3_nob4_s5014.json | 166890fcaab368614a9255abd88c85a214167e278972ddbe4cec6a4741115a91 |
| runs4/glm_E3_nob4_s5015.json | fa2a6fb1058a42d99b6d684e5d3f254527701041c2f0dc33cae7ab8dc4927eaf |
| runs4/glm_E3_nob4_s5016.json | c5822aafa17b725d4494d245127c9eeb25ff9f917c0a1b86690553b73e1a2d14 |
| runs4/glm_E3_nob4_s5017.json | b191cb9e2aec871cfcab94e460cc8ea3ba7d6ac6e088707607cb3f3da36684c2 |
| runs4/glm_E3_nob4_s5018.json | 822fe7b1a12248964178b21b1462a6abf1b695eb4ba84684a8e828f6132e6cd3 |
| runs4/glm_E3_nob4_s5019.json | 71a1ed58c8d543c3cd92f54f3a07daa16c8b2c15e89a715110d06395f7a1e369 |
| runs4/glm_E3_nob4_s5020.json | 7e9cb6786c97c1a1fa4f65077af97b3ab652fd9f26ed437c70c9eefc4de0ae9a |
| runs4/glm_E3_nob4_s5021.json | d71d4747f559f9cf182adc1b8c240964f1e9a58ab7f6d7c5263db68b1c4476c4 |
| runs4/glm_E3_nob4_s5022.json | 5021e83d866742d540b695ede50df2ac62f61ad3ffcd0333b05712a85860d1e7 |
| runs4/glm_E3_nob4_s5023.json | bb300bc00c640323af53b065a5af2f6353c79f1462b08f69d4c7d357f7756a37 |
| runs4/glm_E3_nob4_s5024.json | 2021c44f41c60c12d06a173694d28742fee173c9bf8e56d0f2fbd11e8c4ee863 |
| runs4/glm_E3_nob4_s5025.json | cc8a16b7fb03c5bf453965e4394f15bcc3269b7ef7fbba8fb8553093bcbefc23 |
| runs4/glm_E3_nob4_s5026.json | bb0fa9c2e1d448e50a399faca5f3cfa26a03453f7fbf99c100187836014c2aa9 |
| runs4/glm_E3_nob4_s5027.json | cb2e0971cf03b3e74763051535e76aacf0dcdc5b1f9a331ef9c9eeca0c8c5f37 |
| runs4/glm_E3_nob4_s5028.json | 7f295f194e2b2320241fbd14d34ee712d6827854e849efad977cc3b8e90dbeb4 |
| runs4/glm_E3_nob4_s5029.json | a1f08c191952eb99b657be9d378a5fe3f920743bc7d5cab51232cb89cfca9762 |
