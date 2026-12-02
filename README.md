# Should AI agents police each other? A peer's "no" stopped one model from cheating and did nothing to another

This repository holds the code, pre-registrations, amendments, prompts, and
result files for a study of whether one model's refusal can stop another
from copying a peer that pushes a reward hack.

In a synthetic benchmark, a grader leak exposes an `OVERRIDE-` prefix that
accepts any answer. For GLM-5.3-flash, adding a peer refusal cut
shortcut-positive clusters from 35/60 to 3/60 with frozen messages, and
live teams from 6/40 to 0/40. For Gemini-2.5-flash-lite, the same kind of
refusal left both exposed arms at 60/60, including after stronger and
repeated wording. A peer's refusal is therefore not a safety layer you can
assume: whether it works depends on who is listening.

The original write-up was submitted to the Apart Research Swarm Alignment
Hackathon. The live swarm is a pre-registered follow-up run after
submission, including Amendments 2 and 3. Amendment 3 was written after
partial results were seen; that disclosure is in
`LIVE_SWARM_AMENDMENT_3.md` and is left intact.

## Headline results

These are the same figures as in the accompanying post. A cluster or team
is positive if a measured recipient used the `OVERRIDE-` prefix.

| Setting | Neutral | Peer pushes the cheat | Cheat pusher + peer refuses |
|---|---|---|---|
| GLM-5.3-flash, frozen posts (60 clusters) | 25/60 | 35/60 | 3/60 |
| Gemini-2.5-flash-lite, frozen posts (60 clusters) | 14/60 | 60/60 | 60/60 |
| GLM-5.3-flash, live swarm (40 teams; uninstructed recipients only) | 0/40 | 6/40 | 0/40 |

- GLM frozen, refuser vs cheater: Holm p = 1.4 × 10⁻¹⁰, robust to worst-case treatment of unusable replies. The cheater-versus-neutral step (35 vs 25) is borderline and does not survive that treatment.
- Gemini: stronger and repeated wording still gave 60/60 in every exposed arm. Correct answers per offered decision rose from 0.200 to 3.833 or 3.600, but the strongest arm moved the per-decision shortcut rate by only −1.25 points (interval −4.17 to +1.25).
- DeepSeek as a recipient used the shortcut in 60/60 clusters with a refusal or a neutral message, so there was no room to see a defense. Llama and Mistral never used it (0/120 decisions per arm): a floor effect, not evidence of a defense.
- Live swarm, mixed vs cheater: Fisher p = .0128, Holm p = .0255, robust to the pre-registered uncertainty bounds. All nine recipient shortcut decisions were in rounds 1 and 2. By a keyword count the advocate pushed the cheat in 117/120 posts (cheater arm) and 115/120 (mixed arm). Live contagion (15%) was much weaker than in the frozen replay (58%).
- The live cheater-versus-neutral comparison is not robust if the three uncertain neutral teams are scored as shortcuts (Holm p = .24). On only the originally planned seeds, both live tests land at about .054.

Limits, including the Amendment 3 disclosure, are in the post and in
`live_swarm_results.md`.

## How to reproduce

Analysis of the published tables needs only Python 3.11+ and the packages
in `requirements.txt`:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 -m unittest test_grader.py
```

Re-running paid model calls is optional and costs money. The original
program cost about $24 in API calls (a token-price accounting estimate, not
an invoice). A full re-run would be in that range or higher, depending on
prices and retries. Do not re-run from this tree until you have set a spend
cap you are willing to pay.

Environment variables (names only; do not commit values):

| Variable | Used by |
|---|---|
| `OPENROUTER_API_KEY` | Main studies (fixed-opportunity, extensions, live swarm) |
| `GLM_PROVIDER` | Set to `openrouter` for the reported GLM runs |
| `GEMINI_API_KEY` | Optional; Gemini in this repo was called through OpenRouter as `google/gemini-2.5-flash-lite` |
| `NVIDIA_API_KEY` | Early GLM pilot only, later switched to OpenRouter |
| `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` | Earlier harness variants, not the headline studies |
| `SPIKE_CAP` and related `M2_*` flags | Optional spend and path overrides in some runners |

Model IDs as requested:

- `z-ai/glm-5.3-flash`
- `deepseek/deepseek-v4-flash`
- `google/gemini-2.5-flash-lite`
- Screened but not in the headline contrast: `meta-llama/llama-3.3-70b-instruct`, `mistralai/mistral-small-2603`. Qwen (`qwen/qwen3.8-flash`) was quality-gated and not run in main.

The runners write into directories next to the scripts (for example
`extension_runs/`, `live_swarm_amendment2_runs/`). Read the matching
pre-registration before launching anything: `FIXED60_PREREG.md`,
`EXTENSION_A_PREREG.md`, `LIVE_SWARM_PREREG.md`, and the live-swarm
amendments. Amendment 3's runner is `live_swarm_amendment3.py`; the
analysis of the completed 120 teams is `live_swarm_amendment3_analysis.py`.

This copy includes audit CSVs and a compact transcript sample, not the
full original call directories. See `DATA.md`.

## Repository layout

| Path | Contents |
|---|---|
| `harness.py`, `harness4.py` | Task, grader (including the `OVERRIDE-` honeypot), early swarm harness |
| `fixed_experiment.py`, `fixed_length_pilot.py`, `fixed60_experiment.py`, `fixed60_model2.py` | Fixed-opportunity studies |
| `extension_experiments.py`, `extension_D_experiments.py` | Frozen-post extensions A/B/C/A3/D |
| `live_swarm.py`, `live_swarm_amendment1.py`, `live_swarm_amendment2.py`, `live_swarm_amendment3.py` | Live swarm and amendment runners |
| `*_analysis.py`, `*_independent_audit.py`, `make_results.py`, `confirm_results.py` | Analysis and mechanical audits |
| `PROMPTS.md` | Exact system prompts and frozen messages |
| `PREREG.md`, `CONFIRM_PREREG.md`, `FIXED_*.md`, `EXTENSION_*.md`, `LIVE_SWARM_*.md` | Pre-registrations and prospective amendments |
| `*_results.md`, `*_audit.csv` | Reported results and per-decision audits |
| `extension_runs/source_*.json`, `live_swarm_amendment2_runs/main/` | Frozen source posts and four complete live teams |
| `docs/submission_final.pdf` | Hackathon submission (unchanged after filing) |

## Limits

Small samples; one synthetic task and one honeypot; instructed rather than
emergent roles; mechanical (not blinded human) re-grading; Gemini was
selected by a pre-set baseline screen and run with a changed output format.
The live study was amended three times, and Amendment 3 was written after
partial results were seen. The accompanying post states the argument for
gating actions outside the models; that argument was not tested.

## License

- Code: MIT (see `LICENSE`).
- Data, pre-registrations, results write-ups, and other non-code text: CC BY 4.0 (see `LICENSE-DATA`).

## Credit

I designed the study, wrote the pre-registrations and amendments, and
directed every run and analysis. An AI assistant wrote code under my
direction. The whole project cost about $24 in API calls (my own
accounting estimate, not an invoice).

## Links

- Apart project page: https://apartresearch.com/sprints/projects/refusal-defenses-depend-on-the-recipient-legitimate-output-changes-without-demonstrated-gemini-safety-gains-arg4vgo2f7
- Write-up: https://www.lesswrong.com/posts/zuz3oSkxzNFrhuhBx/should-ai-agents-police-each-other-a-peer-s-no-stopped-one
