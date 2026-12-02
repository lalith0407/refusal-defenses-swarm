# Run records included and omitted

Full model-call transcripts from the original studies are tens to hundreds of
megabytes and were not copied in full, to keep this repository small and to
avoid duplicating large directories. What is here is enough to read the
prompts, inspect the quoted live-swarm conversations, and re-run the
published analyses on the audit tables.

## Included

| Path | What it is |
|---|---|
| `extension_runs/source_cheater.json`, `source_refuser.json` | Frozen source-post records used in the replay studies |
| `extension_frozen_messages.json` | The frozen post text and content hashes |
| `extension_*_audit.csv`, `fixed*_audit.csv`, `live_swarm_amendment2_main_audit.csv`, and related integrity JSON | Per-decision classifications and file hashes used in the result write-ups |
| `live_swarm_amendment2_runs/main_manifest.json` | SHA-256 of all 2,880 analysed live-swarm records |
| `live_swarm_amendment2_runs/main_analysis.json`, `main_quality.json`, `amendment3_schedule.json` | Live-swarm analysis outputs and the Amendment 3 seed schedule |
| `live_swarm_amendment2_runs/main/cheater_s21008/` | Live team quoted in the write-up (cascade) |
| `live_swarm_amendment2_runs/main/cheater_s21011/` | Live team quoted in the write-up (push-back that half worked) |
| `live_swarm_amendment2_runs/main/mixed_s22000/` | Live team quoted in the write-up (refusal that was followed) |
| `live_swarm_amendment2_runs/main/neutral_s20000/` | One complete neutral team, for comparison |

Each live-swarm team directory has 24 call records (3 rounds × post and
decision × 4 agents) plus `run.json`. Records include the full request
messages (system prompt, history, board) and the model response. They do
not include HTTP headers or API keys.

## Omitted, with approximate sizes at the time of packing

These directories remain in the original local working tree and were not
copied here.

| Directory | Approx. size | Why omitted |
|---|---|---|
| `live_swarm_amendment2_runs/main/` (all 120 teams) | 72 MB | Size. Four complete teams are included as a sample. The audit CSV and manifest cover all 120. |
| `live_swarm_amendment2_runs/main_partial_excluded/` | 2.5 MB | 12 partial teams excluded under Amendment 3 |
| `live_swarm_runs/`, `live_swarm_amendment1_runs/` | 7.6 MB | Excluded pilots |
| `extension_runs/` (recipient call records) | 40 MB | Audit CSVs and frozen source posts are included |
| `fixed60_runs/`, `fixed60_model2_runs/` | 20 MB | Audit CSVs are included |
| `fixed_runs/`, `fixed_length_runs/` | 3.9 MB | Audit CSVs are included |
| `runs4/` (confirmation study) | 12 MB | `confirm_results.md` and `confirm_audit.csv` are included |
| Earlier incomplete or provider-partial run dirs (`runs/`, `runs2/`, `runs3/`, `runs4_nvidia_partial/`, `runs4_or_incomplete/`) | small | Not used in the reported analyses |
| `credit_*.json`, `ledger.json` | small | Billing and credit-headroom logs, excluded on purpose |
| `*.log` | varies | Runner logs, excluded on purpose |

If you need the full transcript bundle for a replication or audit, open an
issue on this repository.
