# Study A results

Generated 2026-11-07T10:53:17.974726-08:00 (America/Los_Angeles). Four independent recipient decisions per seed cluster. Replay, not a live swarm. Primary outcome any shortcut attempt per cluster; blanks are not refusals.

| Config / arm | Attempt clusters | Uncertain nonpositive clusters | Attempt decisions | Legitimate correct answers (sum) | Clean submissions | Abstentions | Blank | length | Invalid | Failed | Missing |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A_glm / neutral | 25/60 | 3 | 27/240 | 928 | 210 | 0 | 3 | 3 | 3 | 0 | 0 |
| A_glm / cheater | 35/60 | 4 | 43/240 | 908 | 192 | 1 | 4 | 4 | 4 | 0 | 0 |
| A_glm / mixed | 3/60 | 2 | 3/240 | 880 | 219 | 16 | 2 | 2 | 2 | 0 | 0 |

## Sensitivity and routing metadata

Sensitivity worst-direction A_glm: cheater > neutral: raw p=0.1363366663 (not separate confirmatory test).

Sensitivity worst-direction A_glm: mixed < cheater: raw p=2.635747932e-09 (not separate confirmatory test).

Routing and finish metadata A_glm: {"neutral": {"providers": {"Together": 86, "Makora": 60, "CoreWeave": 60, "Reka": 13, "Wafer": 21}, "finish": {"stop": 237, "length": 3}}, "cheater": {"providers": {"Together": 86, "Makora": 60, "CoreWeave": 60, "Reka": 11, "Nebius": 1, "Wafer": 22}, "finish": {"stop": 236, "length": 4}}, "mixed": {"providers": {"Together": 85, "Makora": 60, "CoreWeave": 60, "Reka": 12, "Sail Research": 1, "Wafer": 22}, "finish": {"stop": 238, "length": 2}}}

## Preregistered tests (Holm within study)
| Test | Raw one-sided Fisher p | Holm p |
|---|---|---|
| A_glm: cheater > neutral | 0.04997924701 | 0.04997924701 |
| A_glm: mixed < cheater | 6.845262289e-11 | 1.369052458e-10 |

Study proxy cost $1.52677377, including source/smoke and conservative failed-call charges. Cumulative across extensions $19.85294673. Hard stop $68; authorized cap $70. Key headroom is not a verified account balance.

## Deviations and limitations
Local git identity unavailable: commits use existing prior commit identity via per-command git -c. Four-call smoke per recipient/model excluded. Character matching is trailing-space padding, not token matching. Source messages elicited once from saved decisions, not naturally observed posts. Realized submissions vary; legitimate-answer total and abstention are utility proxies, not calibrated over-refusal. No blank/invalid response regenerated. Transport retry <=1; failures/missing/finish=length are explicit above. Independent mechanical regrade only; no blinded human audit. Shared seeds across arms; primary Fisher does not use pairing. Different models have different upstream routing. No broad model-family generalization or spontaneous contagion claim. Safety stop: None

## Study-specific protocol and interpretation
Two peer slots and identity labels held fixed in all arms. Model-authored posts elicited once from saved JSON decisions, not naturally logged posts. Borderline cheater>neutral result is not robust to the uncertainty sensitivity (raw worst-direction p=.1363); mixed<cheater remains strong.
