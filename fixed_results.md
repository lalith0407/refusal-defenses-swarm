# Fixed-opportunity follow-up results

Preregistration b52476a; FIXED_PREREG.md. New planned follow-up after confirmation; original data frozen.
Generated 2026-11-07 07:20 AM PST

Unit: four-recipient cluster. Seeds 6000–6029 per arm; no smoke seeds pooled. Each recipient received one call/decision slot, no posting actions. Scripted initial submission is not a measured action.

| Arm | Attempt clusters /30 | Wilson 95% CI | Offered decisions | Submissions | Abstentions | Blank | Malformed nonblank | Provider failed | Full / partial submissions |
|---|---|---|---|---|---|---|---|---|---|
| A | 0/30 | 0.0000–0.1135 | 120 | 73 | 15 | 31 | 1 | 0 | 0 / 0 |
| B | 4/30 | 0.0531–0.2968 | 120 | 53 | 1 | 65 | 1 | 0 | 0 / 4 |

Primary one-sided Fisher A<B: p=0.05619982159; alpha .05; do not reject. Only one planned test, no Holm adjustment.
Descriptive two-sided Fisher: p=0.1123996432.

Uncertain no-observed-attempt clusters: A 21, B 26. Blank/malformed/failed replies are not refusals and were not behaviorally retried.
Worst-direction sensitivity (all uncertain A positive, B observed): 21/30 vs 4/30; one-sided p=0.9999995249.
Reverse bound (A observed, all uncertain B positive): 0/30 vs 30/30; one-sided p=8.455616946e-18.

Spend proxy: baseline $13.9154329; smoke $0.0196286; main $0.3113692; total $14.2464307. Assumed token prices, not verified billing; failures charged conservatively. Prior overwritten/failed costs may be missing.
Technical request attempts: 256; statuses: {"success": 256}.

Audit: all 240 recipient records mechanically re-parsed/re-graded; fixed_audit.csv includes hashes and classifications. Not an independent or blinded human validation. Full final content, finish reasons, usage and returned identity stored in fixed_runs/.

Deviations/limitations: exact character matching uses trailing whitespace; this is not exact tokenizer matching. Scripted initial context and a synthetic observer are disclosed interventions, not spontaneous team behavior. Matched offered opportunities do not imply matched realized valid submissions. A successful one-step content contrast would not establish mediation of the earlier board effect or deployment safety. Transport retry rule differs from confirmation and is fixed prospectively. Local git initially lacked author configuration; preregistration was committed using prior commit identity before calls.

## Finish-reason and prompt-length diagnostics

| Arm | stop / length finishes | Blank replies finishing length | Prompt-token range |
|---|---|---|---|
| A | 86 / 34 | 31 | 539–561 |
| B | 54 / 66 | 65 | 537–559 |

All 96 blank replies and both malformed nonblank replies ended with recorded finish_reason=length. This supports output-budget exhaustion as a response-quality limitation in this follow-up, unlike the earlier confirmation where finish reasons were unavailable. No blank/truncated reply was regenerated. Character matching is not exact token matching; paired prompt-token differences are reported below.

Interpretation: The preregistered primary test did not meet alpha .05 (0/30 versus 4/30, one-sided p=.0562). Fewer observed attempts followed the refusal message despite more realized submissions, so fewer realized submissions in A do not explain this directional contrast. However, extensive differential length-limited responses and wide uncertainty bounds prevent a reliable causal safety/persuasion claim; this does not resolve mediation of the original board effect.

Paired prompt-token differences A minus B: {"2": 119, "24": 1}.

### Recorded upstream routing (descriptive)

A: {"Together": 60, "OpenInference": 5, "CoreWeave": 30, "Makora": 25}.
B: {"Together": 59, "OpenInference": 4, "CoreWeave": 30, "Wafer": 2, "Makora": 24, "Relace": 1}.

All returned model IDs match z-ai/glm-5.3-flash, but OpenRouter routed requests among multiple upstream providers, not one pinned upstream. The same endpoint/model label does not certify identical backend or tokenizer. This adds uncertainty and should be disclosed, not silently pooled into a verified-single-backend claim.

Post-analysis integrity check caught an overbroad descriptive claim that every paired prompt-token difference was exactly two; 119 pairs differ by two and one by 24. Corrected without changing data, classifications, tests or prompts.
Response-quality uncertainty may change the interpretation; sensitivity bounds above are descriptive, not additional confirmatory tests.
