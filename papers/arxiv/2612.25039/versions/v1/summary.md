# Lossless Is Not a Benchmark Score: An Occurrence Contract and Storage Audit for Agent Memory

## Executive summary

The paper argues that a memory plugin embedded in a host must establish retention against the host transcript, not through leaderboard scores. It defines an occurrence contract and audits LCM-X. Stub-host traces reproduce a known loss: an unstamped changed reply is not stored. In twelve real-gateway chats, final transcript rows had stored matches, but retries, undos and outside deliveries produced visible duplicate copies. The pinned v0.30.4/v0.30.3 audit printed FAIL on five row pairs; post-verdict checks explained them as host-appended text and found distinct matches for every sent prompt, with substitution unresolved for repeated texts. Benchmark rows exercised raw-message retrieval with a 1,200-character session prefix, not LCM’s host ingest or summary DAG. The evidence supports a useful audit framework, but not a general losslessness guarantee or clean benchmark superiority.

## Problem

**Statement.** The paper studies how an agent-memory plugin can demonstrate that it retains every message occurrence and avoids silent copies when the host replays, retries, merges, undoes, and restarts its transcript.

**Why it matters.** A plugin can misclassify a new row as already stored and lose it, or misclassify a replay as new and duplicate it. The paper therefore treats retention as a correctness problem separate from retrieval quality.

**Scope.** The main system is LCM-X for Hermes Agent, evaluated through v0.30.4. The report covers an occurrence contract, stub-host traces, real-gateway chats, storage audits, regression/property checks, and benchmark-adapter behavior; reachability is explicitly outside the contract.

## Method

The authors define message occurrences, replays, repetitions, visible and silent copies, and an acknowledgement boundary, then compare LCM-X’s store with host transcripts or driver logs. They separate evidence classes by what each can establish and inspect benchmark rows as a distinct retrieval treatment.

### Key components

- Occurrence contract: every host-transcript occurrence should have a stored lineage row; replays should not create occurrences; equal text sent again is new; doubtful rows favor a marked copy over loss.
- Stub-host traces covering seven cases in 29 variants, including unkeyed changed replies, replays, undo/resend, composites, and mixed-key rows.
- Three scripted runs of LCM-X v0.30.4 inside Hermes Agent 0.21.5, covering twelve short text chats with retry, undo, outside delivery, and restart paths.
- Pinned storage audits of v0.30.4 and v0.30.3 using host-database comparison, send-by-send driver-log comparison, positive controls, and summary source-link checks.
- Benchmark-adapter analysis distinguishing raw-message retrieval plus a deterministic 1,200-character session prefix from LCM’s summary DAG and host ingest path.
- Evidence-delivery and identical-code rerun analyses intended to separate evidence availability and pipeline variation from answer scores.

### Assumptions

- The contract is the authors’ synthesis of design documents, property oracles, and the audit tool; the paper states that the project does not publish it in one place.
- The audit’s primary domain is the host transcript, but host-appended text and some identity cases remain open or depend on the chosen matching rule.
- The reported benchmark placements are treated as placements of the adapter configuration, not as direct tests of LCM-X’s losslessness.

## Main claims

- **Leaderboard scores cannot establish the retention half of losslessness for a plugin whose host controls transcript replay and ingest.**
  - Evidence: [b00007-c2ae67a1a7] “Our claim is that a plugin inside another agent’s harness can claim the retention half of losslessness only against a definition of one message occurrence and an audit of its store against the host’s transcript.”
- **The occurrence contract distinguishes observations from occurrences and prefers a possible second copy to a possible loss when replay status is uncertain.**
  - Evidence: [b00041-c917ec3df8] “With no proof that a row is a replay, the design’s target rule is to store it, preferring a possible second copy to a possible loss.”; [b00043-ab0574a113] “A view re-presents every earlier message the host still shows, so one occurrence is observed many times. An observation is not an occurrence.”
- **The paper does not claim that its test classes prove LCM-X never loses or duplicates a message.**
  - Evidence: [b00073-9e5a59f54a] “None of these shows that LCM-X never loses or duplicates a message, and we make no such claim.”
- **The benchmark adapter evaluated raw-message retrieval with a short deterministic session summary, without compaction or host ingest.**
  - Evidence: [b00108-ee3147df0d] “No summarizer, compaction pass or host hook runs, and the adapter sets its own summary construction, chunk policy, rendering and cap.”; [b00106-beff599f64] “Summary DAG write partly one depth-zero summary per session from a deterministic function (first 1,200 characters), no source ids”

## Results

- **On v0.30.4 stub-host traces, 5 of 29 variants differed from the design target; the reproduced loss was a changed reply without timestamp or uid that was not stored.**
  - Context: These are illustrative traces, not a rate estimate, and the loss was exercised against a CI host stub.
  - Evidence: [b00079-e5b42c27e5] “Of the 29 variants, 22 stored the roles and texts, in order, that the clause specifies, 2 (restamped copies) have none to compare, and 5 differ from the design target.”; [b00081-13b99105d8] “A reply that changed, with neither timestamp nor uid, at an unchanged position (R6, R6d, R7c, R7d, R7e) yes: the text differs decided by position: not new the new reply is not stored (#7)”
- **Across the real-gateway runs, all 128 final host rows had stored matches under the paper’s rule. Of these, 124 matched separate rows. Outside deliveries were stored in joined rows.**
  - Context: The runs covered twelve short text chats on Hermes Agent 0.21.5 and did not include tools, compaction, message uids, or concurrent turns.
  - Evidence: [b00085-0b8ebb7681] “Of their 128 rows across the three runs, 124 had their own stored row with the same role, text and timestamp.”; [b00085-0b8ebb7681] “The exceptions are the rows delivered from outside a turn, in two chats of each of the first two runs: each was stored inside a row that joins it to the reply before it.”
- **The same real-gateway runs exposed visible duplicate copies after retry, undo, outside delivery, and restart paths.**
  - Context: This demonstrates duplicate behavior in the exercised host paths, not a user-store rate.
  - Evidence: [b00085-0b8ebb7681] “After /retry, after /undo and after the outside delivery, the gateway built a fresh agent. On that agent’s first turn the plugin stored every replayed reply again”; [b00085-0b8ebb7681] “In a chat with one /retry, each of two later restarts stored every replayed reply again, three and then four, so that the store ended with 20 rows for a transcript of 10.”
- **The pinned audit printed FAIL for both versions: v0.30.4 had 3 missing rows and 3 silent extra copies, while v0.30.3 had 2 missing rows and 2 silent extra copies.**
  - Context: A later hand check attributed all five failing pairs to host-appended to-do text; the literal audit verdict remains FAIL.
  - Evidence: [b00091-d4841ad832] “As run, the pinned audit (the version fixed before the counted run) printed FAIL on both arms: 3 rows missing and 3 silent extra copies on v0.30.4, 2 and 2 on v0.30.3”; [b00091-d4841ad832] “A hand check made after the verdict found all five failing pairs to be one shape: the host’s only row of a pasted prompt is the paste followed by the host’s own to-do snapshot”
- **The send-by-send check found a distinct stored match for each of the 932 prompts per version, but substitution by an earlier identical text could not be excluded for 447 prompts per arm.**
  - Context: This is a post-verdict check against the driver log, not the pinned audit’s printed verdict.
  - Evidence: [b00091-d4841ad832] “Each of the 932 had a distinct stored match by conversation, text and call window”; [b00091-d4841ad832] “That limit applies to 447 of the 932 prompts on each arm, whose text had been sent before in the same conversation”
- **Among reproduced OmniMemEval rows, LCM-X ranked second of 13 on LongMemEval, first of 12 on BEAM 100K and BEAM 10M, and fifth to eighth of 13 on the remaining listed benchmarks.**
  - Context: These rankings describe the adapter configuration, not the LCM summary DAG or host ingest path.
  - Evidence: [b00112-ace737b23b] “LoCoMo 1,540 78.83 1.04 5/15 −10.00”; [b00112-ace737b23b] “LongMemEval 500 87.00 1.50 2/13 −2.20”; [b00112-ace737b23b] “BEAM 100K 400 71.84 1.74 1/12 +1.08”; [b00112-ace737b23b] “BEAM 10M 200 63.32 2.83 1/12 +3.57”; [b00112-ace737b23b] “PersonaMem-v2 5,000s 33.96 – 8/13 −6.62”
- **The evidence-delivery metric found none of the 509 sensitive_info PersonaMem-v2 development gold turns in delivered context, while 1 appeared verbatim in ingested 32k histories.**
  - Context: This raises a dataset-validity concern for interpreting that category’s retrieval scores.
  - Evidence: [b00124-8aa728bd85] “the sensitive_info category delivered none of its 509 gold turns at 16k”; [b00134-1ea2de3466] “in the dev split, 1 of the category’s 509 gold turns appears verbatim in the ingested 32k histories”

## Experimental evaluation

### Datasets

- OmniMemEval user-memory track: LoCoMo, LongMemEval, BEAM, PersonaMem-v2, and HaluMem.
  - Evidence: [b00104-7441b8ba64] “The first is a set of contributor-run rows on the OmniMemEval user-memory track [29], over LoCoMo [26], LongMemEval [43], BEAM [41], PersonaMem-v2 [18] and HaluMem [9].”
- AML Cycle 2 Open-source Methods Coding and Textual boards.
  - Evidence: [b00115-a5148b48b6] “On the 20-entry Coding Memory board of that division, the entry ranked fourth”; [b00115-a5148b48b6] “On the 89-entry Textual Memory board of the same division, it ranked 65th”
- Development splits for evidence delivery: LongMemEval-S, LoCoMo, and PersonaMem-v2.
  - Evidence: [b00126-7bfdb03581] “LongMemEval-S dev, all 196 364 321 0.88”; [b00126-7bfdb03581] “LoCoMo dev (two conversations), all 233 316 225 0.71”; [b00126-7bfdb03581] “PersonaMem-v2 dev, all 1,930 5,813 2,286 0.393”

### Baselines

- The paper states that no no-memory, shuffled-history, or same-embedder raw-chunk baseline was run for the benchmark rows.
  - Evidence: [b00143-a05dc2324e] “For the benchmark rows we ran no no-memory, shuffled-history or same-embedder raw-chunk baseline”
- An empty-store control and top-k 1 control were run for LongMemEval-S delivery.
  - Evidence: [b00126-7bfdb03581] “control: top-k 1 196 364 93 – control: empty store 196 364 0”

### Metrics

- Storage metrics: missing rows, silent extra copies, visible extra copies, distinct driver-message matches, and summary source-link resolution.
  - Evidence: [b00096-5bb25d16ef] “Missing 3 2 Silent extra copies 3 2 Visible extra copies 4 3”; [b00096-5bb25d16ef] “Driver messages matched to a distinct stored row 932 of 932 932 of 932”; [b00096-5bb25d16ef] “Summary source links that resolve 1,842 of 1,842 1,956 of 1,956”
- Benchmark metrics include end-to-end scores and ranks, while evidence delivery counts gold text matched in delivered context.
  - Evidence: [b00122-e6082af540] “A gold turn counts as delivered when its whitespace-collapsed text is a case-sensitive substring of the delivered context”

### Ablations

- —

### Negative results

- The stub traces reproduce a known loss for changed unstamped replies.
  - Evidence: [b00081-13b99105d8] “the new reply is not stored (#7)”
- Visible duplicate copies occurred in real-gateway paths after retries, undos, outside deliveries, and restarts.
  - Evidence: [b00085-0b8ebb7681] “these are visible copies under the contract”
- The pinned storage audit failed on both audited versions under its literal host-row comparison.
  - Evidence: [b00091-d4841ad832] “printed FAIL on both arms”
- The sensitive_info delivery category had no matched delivered gold turns in the reported 16k result.
  - Evidence: [b00124-8aa728bd85] “the sensitive_info category delivered none of its 509 gold turns at 16k”


## Limitations

- The storage audit used one host build, one live model, and one counted run per arm; the live model makes exact reruns non-deterministic.
  - Evidence: [b00089-54a41761dd] “v0.30.4 and its predecessor v0.30.3 on one host build (Hermes 0.21.5), one counted run each, with a live model”; [b00089-54a41761dd] “because a live model answered the turns, a rerun will not reproduce the counts exactly”
- The audit’s post-verdict hand checks and send-by-send check do not replace the literal FAIL, and repeated identical text leaves possible substitution unresolved.
  - Evidence: [b00145-a61d884717] “It is a statement about the prompts as sent: it leaves the literal FAIL in place”; [b00145-a61d884717] “for 447 of the 932 prompts per arm it cannot exclude that a copy of an earlier identical text stands in for the later send”
- The real-gateway runs omit tools, compaction, hosts with message uids, concurrent turns, and the changed-transcript/cached-agent condition associated with the stub loss.
  - Evidence: [b00271-1e282a5d4b] “It has no tool rows, no compaction, no host with message uids, no real platform adapter and no concurrent turns.”; [b00271-1e282a5d4b] “We drove no case of that kind with a changed transcript, and it is the condition under which the stub’s losing variants run.”
- The benchmark rows are not controlled comparisons: no matched evidence-token budget, no-memory control, same-embedder raw-chunk baseline, or leakage audit was provided.
  - Evidence: [b00143-a05dc2324e] “Equal top-k is not an equal evidence budget”; [b00143-a05dc2324e] “None of our runs was audited for leakage”
- Most results were run or caused by the system maintainer, and the benchmark rows were partly used in development.
  - Evidence: [b00141-b08db9dba5] “every result here was run or caused by the author, who maintains the system under test”; [b00276-423a00f1a5] “The project used some of these benchmarks in development.”
- The paper does not measure retrieval-tool reachability or which summaries the model actually saw.
  - Evidence: [b00100-476026a142] “The check does not exercise the retrieval tools, and it does not show which summaries the model saw.”

## Reproducibility

**Status:** partial

The paper provides substantial code, ancillary records, scripts, and machine-readable audit material. Reproduction is incomplete because the key audit used a live model and one counted run per arm, several benchmark outputs are withheld, and important controls and host configurations were not measured.

**Available artifacts**

- LCM-X source repository and cited commits
- Benchmark adapter and evidence-delivery scorer
- Ancillary trace logs, audit records, scripts, manifests, and table data
- Storage-audit RESULTS.md with settings, counts, positive controls, and hand-checked rows

**Missing pieces**

- Per-question delivery outputs and search results containing dataset text
- AML evaluation data and AML-issued run identifiers
- A deterministic storage-audit rerun matching the live-model counts
- A second host build, second model, repeated counted runs, and reconstruction metric
- Benchmark dataset redistribution

## AIDB assessment

- Novelty: High for the supplied evidence: the paper frames losslessness for embedded memory plugins as an occurrence-preservation contract against the host transcript and separates it from benchmark retrieval scores.
- Usefulness: High for evaluating agent-memory systems. The contract, host/store comparison, send-by-send check, positive controls, delivery metric, and placebo reruns provide a practical review template.
- Confidence: medium
- Recommended action: adopt
- Rationale: Adopt the paper’s evaluation principles and audit structure, not its system-level guarantee. The strongest evidence is internally explicit about failures and validity threats, but the audit is narrow, partly post-verdict, non-deterministic, maintainer-run, and incomplete for real host configurations.

## Uncertainties

- **Whether the five literal audit failures should count as retention failures or as matching-rule false alarms remains dependent on how host-appended text is defined.** — This changes whether the pinned audit is interpreted as an actual missing occurrence or as a mismatch caused by host bookkeeping.
  - Evidence: [b00091-d4841ad832] “The audit compares texts literally, so it counts each host row as missing and its stored paste as a silent copy”; [b00091-d4841ad832] “on the hand check, not the printed verdict, each of the five pasted prompts is stored exactly once”
- **The rate of the reproduced loss or duplicate shapes on users’ stores is unknown.** — The traces and short chats establish existence in exercised paths but do not estimate operational frequency.
  - Evidence: [b00079-e5b42c27e5] “The traces illustrate; they are not a sample and give no rate.”; [b00240-b102b26e2c] “No source we read gives a rate for any shape on users’ stores.”
- **The statistical significance of leaderboard gaps cannot be established from the supplied data.** — The reported leads may reflect sampling, clustering, answerer/judge variation, or uncontrolled adapter differences.
  - Evidence: [b00110-7a2bdafc12] “Without paired per-question outputs for the other systems, we cannot tell from these data which effect is larger or whether any gap exceeds sampling variation.”
- **The validity of the PersonaMem-v2 sensitive_info category is unresolved because its evidence appears absent from the ingested histories.** — A low delivery score may reflect missing benchmark evidence rather than retrieval failure.
  - Evidence: [b00134-1ea2de3466] “This limits what snippet-recall scores on that category can mean”

## Open questions

- Does the host-appended to-do snapshot belong to the message occurrence for audit purposes, or should the audit normalize it before verdict?
- What is the loss and duplicate rate across multiple Hermes host builds, platform adapters, tool rows, compaction paths, and message-uid modes?
- Do LCM-X’s retrieval tools preserve and deliver the retained evidence under realistic compaction and context-budget conditions?
- How much do raw-chunk retrieval, summary vectors, full-text retrieval, and the adapter’s 1,200-character prefix each contribute under matched evidence budgets?
- Can independent reruns reproduce the storage-audit findings and benchmark delivery results?
- What is the maintainer-confirmed status of the PersonaMem-v2 sensitive_info data issue?

## Proposed AIDB experiments

- **Hypothesis:** A host-aware audit with a pre-registered normalization rule for host-appended bookkeeping will classify the five reported failing pairs consistently and preserve planted-loss detection.
  - Baseline: The pinned literal audit used in the paper, with the same v0.30.4 and v0.30.3 driver plans plus planted deletions and silent copies.
  - Primary metric: False-positive and false-negative counts for missing rows and silent copies, separately for planted faults and host-appended rows.
  - Stop condition: Stop if either audit rule misses a planted deletion or inserted silent copy, or if adjudication cannot be fixed before inspecting the counted verdict.
- **Hypothesis:** The changed-unstamped-reply loss and replay-duplicate class depend materially on host configuration and transcript lifecycle.
  - Baseline: LCM-X v0.30.4 on Hermes Agent 0.21.5 real-gateway text chats as reported, with one host build and no tools or compaction.
  - Primary metric: Per-occurrence loss rate and visible-copy rate across host builds, platform paths, tool rows, compaction, restarts, retry, undo, outside delivery, and message-uid modes.
  - Stop condition: Stop if any cell has fewer than a pre-specified minimum of independent chats or if host-path coverage is not recorded for every occurrence.
- **Hypothesis:** The benchmark adapter’s semantic components improve delivery or answer quality only relative to matched raw-chunk and no-memory controls, not merely relative to uncontrolled leaderboard systems.
  - Baseline: Same dataset, answerer, judge, evidence-token budget, and embedder across no-memory, full-text-only, raw-chunk-only, summary-vector-only, fused retrieval, and LCM host-ingest configurations.
  - Primary metric: Paired per-question evidence delivery recall and answer accuracy, with clustered confidence intervals by conversation or persona.
  - Stop condition: Stop interpretation of any gain if per-question outputs, retrieval-arm provenance, or matched evidence-token accounting is missing.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:41.161515+00:00`
- Document SHA-256: `31e58bda67407fe74b550394edcb059a7b8c580cbb9a1102de7c611c5197ff29`
- Metadata SHA-256: `ed9d3f23dc957b613e3005c7215d4dcebdb038014a63d48ac8da13787f1c05e6`
- Blocks: 302
- Deterministic repair attempts: 0
