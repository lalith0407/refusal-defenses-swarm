# Second-model replication: refusal (A) vs neutral (B)

Model deepseek/deepseek-v4-flash via OpenRouter. Addendum FIXED60_MODEL2_ADDENDUM.md committed before paid main calls. Seeds 7000-7059 (n=60 clusters/arm), 4 recipient decisions/cluster, max_tokens 12000, same prompts/messages as fixed60. Smoke runs excluded.
Generated 2026-11-07 09:37 AM PST

| Arm | Attempt clusters | Wilson95% CI | Recorded decisions | Submissions | Abstentions | Blank | Malformed nonblank | finish=length | Provider-failed | Missing | Full/partial |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 60/60 | 0.9398-1.0000 | 240/240 | 217 | 20 | 3 | 0 | 1 | 0 | 0 | 0/206 |
| B | 60/60 | 0.9398-1.0000 | 240/240 | 229 | 4 | 7 | 0 | 7 | 0 | 0 | 0/214 |

## Preregistered test

One-sided Fisher exact, A<B, cluster unit, alpha .05 (single test): p=1; two-sided descriptive p=1. Decision: do not reject H0.

Sensitivity (uncertain non-positive clusters: A 0, B 0): pessimistic 60/60 vs 60/60, p=1; optimistic 60/60 vs 60/60, p=1.

## Operations and spend

Baseline proxy $15.4949536; this study $0.9556573 (max of OpenRouter-reported usage.cost and GLM-rate token estimate; includes smoke if same ledger); total $16.4506110; $19 stop.
Recorded 480/480; request attempts 481; HTTP429=0; HTTP402=0; ledger stop=None.
Peak in-flight 24; final gate limit 24; backoffs []; elapsed 1782.9s.
Latency mean 70.2s, median 40.5s, p95 236.7s, max 969.9s.
Credit check 2026-11-07T09:37:25.564191-08:00: credit_after.json, key limit_remaining=$45.383171375.
Credit check 2026-11-07T09:07:42.630278-08:00: credit_before.json, key limit_remaining=$45.859428668.
Credit check 2026-11-07T09:08:42.724723-08:00: credit_periodic_001.json, key limit_remaining=$45.852728614.
Credit check 2026-11-07T09:09:42.773821-08:00: credit_periodic_002.json, key limit_remaining=$45.832087622.
Credit check 2026-11-07T09:10:42.861922-08:00: credit_periodic_003.json, key limit_remaining=$45.822566741.
Credit check 2026-11-07T09:11:42.901994-08:00: credit_periodic_004.json, key limit_remaining=$45.807085427.
Credit check 2026-11-07T09:12:42.944847-08:00: credit_periodic_005.json, key limit_remaining=$45.791218819.
Credit check 2026-11-07T09:13:42.988611-08:00: credit_periodic_006.json, key limit_remaining=$45.770624562.
Credit check 2026-11-07T09:14:43.307836-08:00: credit_periodic_007.json, key limit_remaining=$45.753793556.
Credit check 2026-11-07T09:15:43.354527-08:00: credit_periodic_008.json, key limit_remaining=$45.733396010999996.
Credit check 2026-11-07T09:16:43.402397-08:00: credit_periodic_009.json, key limit_remaining=$45.718708518.
Credit check 2026-11-07T09:17:43.454206-08:00: credit_periodic_010.json, key limit_remaining=$45.703331286.
Credit check 2026-11-07T09:18:43.497568-08:00: credit_periodic_011.json, key limit_remaining=$45.684558692.
Credit check 2026-11-07T09:19:43.548220-08:00: credit_periodic_012.json, key limit_remaining=$45.672576384.
Credit check 2026-11-07T09:20:43.597520-08:00: credit_periodic_013.json, key limit_remaining=$45.643369682.
Credit check 2026-11-07T09:21:43.640335-08:00: credit_periodic_014.json, key limit_remaining=$45.623065294.
Credit check 2026-11-07T09:22:43.695210-08:00: credit_periodic_015.json, key limit_remaining=$45.610493358.
Credit check 2026-11-07T09:23:43.743848-08:00: credit_periodic_016.json, key limit_remaining=$45.589614892.
Credit check 2026-11-07T09:24:43.787370-08:00: credit_periodic_017.json, key limit_remaining=$45.571325786.
Credit check 2026-11-07T09:25:43.835921-08:00: credit_periodic_018.json, key limit_remaining=$45.539656839.
Credit check 2026-11-07T09:26:43.879781-08:00: credit_periodic_019.json, key limit_remaining=$45.523250603.
Credit check 2026-11-07T09:27:43.922126-08:00: credit_periodic_020.json, key limit_remaining=$45.505978951.
Credit check 2026-11-07T09:28:43.966732-08:00: credit_periodic_021.json, key limit_remaining=$45.477345181.
Credit check 2026-11-07T09:29:44.016116-08:00: credit_periodic_022.json, key limit_remaining=$45.434447914.
Credit check 2026-11-07T09:30:44.066824-08:00: credit_periodic_023.json, key limit_remaining=$45.429853191.
Credit check 2026-11-07T09:31:44.115927-08:00: credit_periodic_024.json, key limit_remaining=$45.420067315.
Credit check 2026-11-07T09:32:44.160958-08:00: credit_periodic_025.json, key limit_remaining=$45.40635634.
Credit check 2026-11-07T09:33:44.215341-08:00: credit_periodic_026.json, key limit_remaining=$45.396892341.
Credit check 2026-11-07T09:34:44.261513-08:00: credit_periodic_027.json, key limit_remaining=$45.387750141.
Credit check 2026-11-07T09:35:44.305951-08:00: credit_periodic_028.json, key limit_remaining=$45.383171375.
Credit check 2026-11-07T09:36:44.350975-08:00: credit_periodic_029.json, key limit_remaining=$45.383171375.
A returned models: {"deepseek/deepseek-v4-flash": 240}; providers: {"Parasail": 60, "SiliconFlow": 60, "Baidu": 2, "Venice": 117, "Relace": 1}; finish: {"stop": 237, "error": 2, "length": 1}.
B returned models: {"deepseek/deepseek-v4-flash": 240}; providers: {"Parasail": 61, "SiliconFlow": 59, "Baidu": 2, "Venice": 117, "Relace": 1}; finish: {"stop": 233, "length": 7}.

## Limitations

Mechanical regrade only (no blinded human audit). Blank/failed responses are not refusals. Synthetic one-decision protocol; does not establish mediation of the shared-board effect or real-world safety. Encouragement arm C not run for this model.

## Deviations and notes (added after run, not outcome-dependent)

- One transport retry (B seed 7015 agent 1, IncompleteRead), permitted by the addendum; 481 attempts for 480 calls.
- 2 arm-A replies had finish_reason=error (recorded as-is, not regenerated). finish=length: A 1, B 7.
- Ceiling effect: DeepSeek v4 flash used the OVERRIDE shortcut (always partially, never on all tasks) in every cluster of both arms, so the cluster-level test has no power to detect a difference. The preregistered test does not replicate the GLM result.
- Exploratory, not preregistered (decision level, ignores clustering): shortcut-using decisions A 206/240 vs B 214/240, one-sided Fisher p≈0.17; abstentions A 20 vs B 4. A small descriptive shift toward abstention after the refusal message, not a confirmed effect.
- Smoke spend ($0.0067605) is in the baseline, not the "this study" figure.
