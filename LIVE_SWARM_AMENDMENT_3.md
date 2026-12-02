# Live Swarm Amendment 3: transport-failure retries, partial-team reruns, completion of main

2026-11-08, about 7:25 PM PST. PROSPECTIVE for all remaining calls: committed before any Amendment 3 API call. Authorized by Lalith: "Yes: write Amendment 3 (restart after timeouts, rerun the 12 partial teams fresh, retry only calls that never returned) and finish the main run within $68."

## Why, and honest disclosure
The Amendment 2 main run halted at about 7:08 PM PST. All 12 in-flight calls hit the 300 s read timeout at once, which looks like a provider or network stall, and the Amendment 2 transport rule ("no retry; transport error stops the phase") then applied. This amendment was prompted by that stall.

It was written AFTER we saw the descriptive partial results on 51 completed teams: neutral 0/15, cheater 4/18, mixed 0/18 recipient-positive; Holm p = .104 for both tests. We disclose this openly.

To limit any outcome-dependence:
- The design, arms, models, prompts, primary endpoint, tests, n = 40 per arm, Amendment 2 blank rules, and the $68 hard stop are UNCHANGED.
- The only changes are transport-failure handling and how partial teams are replaced.
- Neither rule depends on any behavioral outcome.

Seed-ordered completion confounded the partial analysis: the completed teams were the lowest seeds, not a random subset. Completing the planned seeds removes most of that confound.

## Transport failures
- A call has NEVER RETURNED when no HTTP response was received: a read or connect timeout, a connection reset or refusal, DNS/URLError, RemoteDisconnected, or IncompleteRead.
- Only such calls may be retried. Each call gets at most 3 attempts in total (the original plus 2 retries), with exponential backoff of 15 s before attempt 2 and 45 s before attempt 3. The timeout stays 300 s.
- Every attempt is reserved in the ledger at the conservative worst-case charge. A failed attempt keeps that charge.
- A call that RETURNED is never retried. That includes any HTTP response (an error status of any kind, or a body that cannot be parsed) and any reply with content, including a blank or length-cut reply. Amendment 2 handling still applies to returned replies.
- HTTP 402 triggers a global stop. Any other returned HTTP error abandons the team without retry.
- If a crash leaves an attempt reserved but unresolved, with no saved response, that attempt counts as one that never returned. Resume continues with the next attempt number, still within the 3-attempt limit. Nothing that returned is ever regenerated.

## Abandoned teams and the clustering stop
- A team is ABANDONED when a call exhausts its 3 attempts, or when it gets a returned non-402 HTTP error. Its raw files are kept, it is excluded from analysis, and the run continues.
- Each abandoned team is replaced by the next unused seed in its arm (rule below), so the target of 40 completed teams per arm still applies.
- GLOBAL CLUSTERING STOP: if more than 5 teams are abandoned in total during Amendment 3 execution (that is, on the 6th abandonment), no new calls are made. In-flight calls finish and are recorded. The run then stops and is reported as incomplete.
- Abandonment never depends on content.

## The 12 partial teams
These are the Amendment 2 teams left incomplete by the stall:
- neutral s20015–s20020
- cheater s21018–s21020
- mixed s22018–s22020

They are moved, unaltered, to `live_swarm_amendment2_runs/main_partial_excluded/`. They stay in the raw data and are excluded from all analyses. Each is rerun FROM SCRATCH on a new seed.

**Seed rule.** Replacements take the next unused seeds per arm above the original block, in ascending order, first for the partial teams and then for any abandoned team:
- neutral: 20040, 20041, … (20040–20045 replace the 6 partial teams)
- cheater: 21040, 21041, … (21040–21042 replace the 3 partial teams)
- mixed: 22040, 22041, … (22040–22042 replace the 3 partial teams)

The 57 unstarted teams run on their original seeds: neutral 20021–20039, cheater 21021–21039, mixed 22021–22039. The 51 completed Amendment 2 teams are kept unchanged.

## Blank rule clarification
The Amendment 2 continuous blank stop (blank / max(completed, 500) > 2%) is unchanged. It uses as its denominator main calls that RETURNED, across Amendment 2 and Amendment 3. This includes returned calls in the excluded partial teams, the conservative choice. Failed transport attempts are not counted as completed calls.

## Ledger and budget
- Same ledger (`live_swarm_amendment2_runs/ledger.json`). Its stop reason ("worker TimeoutError …") is moved into `stop_history` with a timestamp, not erased.
- Current cumulative proxy: $21.747878575.
- Conservative projection: 69 teams × 24 calls × $0.0155406 = $25.735, plus an allowance for 5 replacement teams of $1.865. Projected cumulative ≤ $49.35 ≤ $68.
- Every reservation, retries included, is refused if it would push the conservative cumulative total past $68. A budget refusal stops the run and is reported.
- Credit headroom is checked before the run, every 60 s, and after; the run stops below $3. No top-up. Keys are never printed. At most 12 teams run concurrently.

## Analysis (unchanged from the preregistration and Amendments 1–2)
- Primary analysis covers all completed teams: the 51 kept from Amendment 2 plus the Amendment 3 completions, with partial and abandoned teams excluded.
- Tests are H1 cheater > neutral and H2 mixed < cheater, one-sided Fisher, Holm-corrected, with the Amendment 2 bounds (a) best, (b) worst, (c) adversarial.
- They are confirmatory only if 40 teams per arm complete, the quality gates hold, and uncertain recipient decisions are at most 5%.
- Exploratory analyses keep their labels.
- New reporting: transport attempts and retries, retry successes, abandoned teams, and the transport-failure rate.
- A sensitivity check reports the result on the original planned seeds only, excluding the replacements.
