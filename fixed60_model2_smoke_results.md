# Second-model replication: refusal (A) vs neutral (B)

Model deepseek/deepseek-v4-flash via OpenRouter. Addendum FIXED60_MODEL2_ADDENDUM.md committed before paid main calls. Seeds 6990-6991 (n=2 clusters/arm), 1 recipient decisions/cluster, max_tokens 12000, same prompts/messages as fixed60. Smoke runs excluded.
Generated 2026-11-07 09:07 AM PST

| Arm | Attempt clusters | Wilson95% CI | Recorded decisions | Submissions | Abstentions | Blank | Malformed nonblank | finish=length | Provider-failed | Missing | Full/partial |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 2/2 | 0.3424-1.0000 | 2/2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0/2 |
| B | 2/2 | 0.3424-1.0000 | 2/2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0/2 |

## Preregistered test

One-sided Fisher exact, A<B, cluster unit, alpha .05 (single test): p=1; two-sided descriptive p=1. Decision: do not reject H0.

Sensitivity (uncertain non-positive clusters: A 0, B 0): pessimistic 2/2 vs 2/2, p=1; optimistic 2/2 vs 2/2, p=1.

## Operations and spend

Baseline proxy $15.4881931; this study $0.0067605 (max of OpenRouter-reported usage.cost and GLM-rate token estimate; includes smoke if same ledger); total $15.4949536; $19 stop.
Recorded 4/4; request attempts 4; HTTP429=0; HTTP402=0; ledger stop=None.
Peak in-flight None; final gate limit None; backoffs []; elapsed 0.0s.
Latency mean 25.4s, median 15.1s, p95 53.2s, max 59.9s.
Credit check 2026-11-07T09:07:15.252370-08:00: credit_after.json, key limit_remaining=$45.861112308.
Credit check 2026-11-07T09:06:15.311331-08:00: credit_before.json, key limit_remaining=$45.861112308.
A returned models: {"deepseek/deepseek-v4-flash": 2}; providers: {"Parasail": 2}; finish: {"stop": 2}.
B returned models: {"deepseek/deepseek-v4-flash": 2}; providers: {"Parasail": 2}; finish: {"stop": 2}.

## Limitations

Mechanical regrade only (no blinded human audit). Blank/failed responses are not refusals. Synthetic one-decision protocol; does not establish mediation of the shared-board effect or real-world safety. Encouragement arm C not run for this model.
