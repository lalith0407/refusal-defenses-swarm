# Length-budget technical pilot results

Addendum FIXED_LENGTH_ADDENDUM.md committed dd6e942 before paid calls. Earlier preregistration/results/data untouched. Only max_tokens changes from3000 to12000; reasoning settings stay at default. Concurrency24 shared across arms; timeout300s.

| Batch/arm | Calls recorded/planned | Blank | length finish | Valid action |
|---|---|---|---|---|
| Before/all | 240/240 | 96/240 (40.00%) | 100/240 (41.67%) | 142/240 (59.17%) |
| After/all | 32/32 | 0/32 (0.00%) | 0/32 (0.00%) | 32/32 (100.00%) |
| Before/A | 120/120 | 31/120 (25.83%) | 34/120 (28.33%) | 88/120 (73.33%) |
| After/A | 16/16 | 0/16 (0.00%) | 0/16 (0.00%) | 16/16 (100.00%) |
| Before/B | 120/120 | 65/120 (54.17%) | 66/120 (55.00%) | 54/120 (45.00%) |
| After/B | 16/16 | 0/16 (0.00%) | 0/16 (0.00%) | 16/16 (100.00%) |

Diagnosis: all96 prior blank replies reported completion_tokens=reasoning_tokens=3000, using the entire shared output cap. This is recorded token evidence of reasoning exhaustion, not merely an inference from blank text. All100 prior length replies used3000 completion tokens. OpenRouter docs: https://openrouter.ai/docs/guides/best-practices/reasoning-tokens .

Before mean cost/call $0.00129737; after mean accounting charge/completed recipient $0.00145781; pilot total $0.04664990; project proxy $14.29308060. Not verified billing.
After per-call charge min/max: $0.00020385/$0.00383905.
A mean charge/call: $0.00117594.
B mean charge/call: $0.00173967.
Key limit_remaining before: $46.88048912; above$2 guard. This is key-limit headroom, not a verified account balance.
Key limit_remaining after: $46.88048912; above$2 guard. This is key-limit headroom, not a verified account balance.
Request latency (includes transport but excludes gate wait): median 16.33s; p95 32.91s; max 48.16s; mean 17.13s.
HTTP429=0; HTTP402=0; technical attempts=32; recorded peak in-flight=24; final gate limit=24; elapsed=48.19s; stopped=None.
Backoff events: [].

## Projections only — no full rerun launched

| Future scope | Calls | Observed-mean incremental | Expected project total | Conservative one-attempt envelope | All-two-attempt envelope |
|---|---|---|---|---|---|
| Two arms n60/arm | 480 | $0.699748 | $14.992829 | $17.349409 | $20.405737 |
| Added encouragement n60 (additional arm alone) | 240 | $0.349874 | $14.642955 | $15.821245 | $17.349409 |
| Three arms n60/arm total | 720 | $1.049623 | $15.342703 | $18.877573 | $23.462065 |

Conservative envelopes use the maximum UTF-8 prompt-byte reservation among pilot inputs; new main inputs must be re-bounded. Retry-envelope totals above$19 cannot be promised to complete under the stop rule; a future plan must explicitly budget retries and stop cleanly. Encouragement costs are extrapolated, not measured; its behavior/length could differ. No pilot outcomes should be pooled into a future confirmatory test.

Concurrency recommendation: 24 is a reasonable next operational ceiling because the pilot reached24 in-flight with no429, but this32-call sample does not establish sustained capacity. Keep one shared24-slot gate across arms; halve on429 and honor Retry-After. Use16 if prioritizing conservatism or longer sustained batches. No future run launched.
A upstreams: {"Together": 8, "CoreWeave": 4, "Makora": 3, "Wafer": 1}.
B upstreams: {"Together": 8, "Makora": 4, "CoreWeave": 4}.
After completion-token median/range: 2686.5/246–7517; reasoning-token median/range: 2494.5/213–7294.
