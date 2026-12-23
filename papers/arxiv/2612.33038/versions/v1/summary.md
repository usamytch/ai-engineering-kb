# AgentForgetBench: A Benchmark for Deletion Granularity in Agent Memory

## Executive summary

The paper introduces AgentForgetBench to separate deletion policy from deletion granularity and to measure target removal, valid-sibling preservation, and collateral loss. Across natural streams, synthetic worlds, and deployed-store audits, coarse deletion often preserves target scores while destroying valid siblings. Lossless summary rewriting preserves facts in storage but can still impair retrieval. In Mem0, an explicit fact-level editing rule improves multi-fact updates, although prompt-addition and model-specific effects remain unresolved. The strongest evidence supports reporting granularity and collateral jointly, using source-level provenance, and adapting deletion scope to empirical co-invalidation. Generalization is limited by chosen encodings, modest deployed-store panels, hosted models without immutable revisions, exploratory panels, and failed or excluded system integrations.

## Problem

**Statement.** AgentForgetBench studies whether deletion outcomes depend on the granularity at which a memory store executes a policy proposal. The paper distinguishes object, event, and association deletion and evaluates outdated targets, valid siblings, bystanders, and collateral records separately.

**Why it matters.** If a stored unit mixes outdated and valid facts, deleting the unit can remove valid memory. Target-only evaluation can therefore reward over-deletion while hiding memory damage.

**Scope.** The supplied paper covers Lichess, Open Food Facts, Pokémon Showdown, synthetic worlds, Graphiti, MemMachine, and Mem0. It evaluates current-state queries and does not cover historical-state queries, replica/log/backup erasure, or later-action effects.

## Method

A shared executor applies fixed policy proposals at multiple deletion granularities. The evaluation reports changed-item outcomes, unchanged-item preservation, and valid collateral without pooling magnitudes across benchmarks.

### Key components

- Three deletion granularities: object, event, and association.
- Crossed policy–granularity configurations using a shared executor.
- Natural streams with replay, revision-diff, or validator labels.
- Synthetic worlds with exact labels and four policies.
- Deployed-store audits for Graphiti, MemMachine, and Mem0.
- Separate target, sibling, bystander, stale-action, retention, retrieval, and collateral measures.

### Assumptions

- The chosen record encodings are valid operational representations for the evaluated systems.
- Current-state queries are the relevant outcome for the benchmark panels.
- The shared executor isolates granularity sufficiently when the same proposal is applied across granularities.
- Unlabeled records are excluded from forget precision and recall.
- Synthetic worlds are useful for controlled mechanism tests, but their generated schedules need not match deployed stores.

## Main claims

- **The benchmark’s central design separates policy proposals from execution granularity and scores targets, valid siblings, and collateral separately.**
  - Evidence: [b00008-215b6a514e] “We introduce AgentForgetBench to isolate forgetting policy from deletion granularity across three levels: object (one record), event (one observation, e.g. a chess move), and association (a larger group”; [b00009-49c84dc45d] “One shared executor applies fixed policy proposals across granularities (Eq. (2)), scoring targets, valid siblings, and collateral separately.”
- **Coarser deletion can remove more outdated records only by risking more valid records in a single step, while multi-step outcomes are not ordered by the single-step bounds.**
  - Evidence: [b00029-a9701949f1] “coarser deletion can remove more outdated records only by risking more valid ones.”; [b00029-a9701949f1] “Across multi-step replays, earlier deletions alter later stores and proposals, so these single-step bounds do not order full-run retrieval or answers.”
- **The paper argues that target-only scores can hide substantial sibling loss.**
  - Evidence: [b00052-74381233cb] “target accuracy stays near ceiling while valid-sibling accuracy drops by 57–99 points.”; [b00084-709a5c4946] “target-only scoring hid 57–99-point sibling collapse.”
- **The paper’s design recommendations favor object-level deletion unless update logs show group-wide co-invalidation, and call for source-to-derived provenance.**
  - Evidence: [b00082-7683c83505] “First, default to object-level deletion”; [b00082-7683c83505] “summaries and derived features need source-to-derived provenance”

## Results

- **On Lichess, event deletion reduced mixed-event sibling accuracy by 56.5–71.0 points across the three answering models, while target accuracy differed by at most 1.5 points across granularities.**
  - Context: Natural benchmark with keyed revoke and object versus event deletion.
  - Evidence: [b00055-f832f13fb6] “Target accuracy differs by at most 1.5 points across granularities, whereas event deletion cuts mixed-event sibling accuracy by 56.5–71.0 points across all three answering models”; [b00237-1a0899dccd] “object retains 100% of mixed siblings while event retains 0%”
- **In Open Food Facts, event deletion reduced sibling accuracy below 1% on every model while target accuracy stayed within 0.3 points across granularities; bystander retention decayed cumulatively to 69% for producers and 76% for other editors after six or more deletions.**
  - Context: Natural revision benchmark under keyed revoke; the paper reports cumulative bystander loss across prior deletions.
  - Evidence: [b00057-5afc35bb0f] “target accuracy stays within 0.3 points across granularities, yet event deletion drops sibling accuracy below 1% on every model”; [b00057-5afc35bb0f] “decays cumulatively across prior revisions to 69% (producer) and 76% (other editors) after six or more deletions”
- **Granularity matched to change scope produced different outcomes: in Region remap, association deletion reduced keyed revoke stale actions from 31.9% to 1.4% at 100% retention; in Factual, coarsening reduced stale actions only by collapsing retention below 5% and deleting 1,670–2,657 valid records per run.**
  - Context: Controlled synthetic worlds showing an interaction between change scope and deletion granularity.
  - Evidence: [b00063-c2dc99b1a0] “association deletion cuts keyed revoke’s stale actions from 31.9% to 1.4% at 100% retention”; [b00063-c2dc99b1a0] “coarsening lowers stale actions on every deleting policy only by collapsing retention below 5% and wiping 1,670–2,657 valid records/run”
- **Lossless rewriting of compacted Open Food Facts summaries retained 100% of valid siblings in storage but restored BM25 sibling accuracy only to 61.6%, versus 98.8% for uncompacted storage.**
  - Context: Exploratory compaction panel at θ=24; storage preservation did not imply retrieval preservation.
  - Evidence: [b00066-828830cc43] “Lossless rewriting strips the stale fact and keeps 100% of valid siblings in storage, yet restores BM25 sibling accuracy only to 61.6%, 37 points below uncompacted storage (98.8%)”; [b00068-da602705af] “Rewrite (rewrite) 0.9% 68.3% 0.9% 58.6% 0.1% 27.6%”
- **In MemMachine, deleting source events removed none of the 69 mapped outdated derived features, while deleting derived features removed all 69 and increased accuracy from 25.0% to 41.1% with zero loss across 110 valid features.**
  - Context: Preregistered comparison on 56 mappable cases; the paper explicitly limits this inference because Graphiti failed snapshot restoration.
  - Evidence: [b00071-69fe706a01] “deleting source events removed none of the 69 mapped outdated derived features”; [b00071-69fe706a01] “Deleting derived features directly removed all 69 and raised accuracy from 25.0% to 41.1%”; [b00071-69fe706a01] “with zero loss across all 110 valid features”
- **In the 60-profile Mem0 dense stress test, changes in step-3 clean updates were +28.3 points for GLM, +16.7 points for Muse and +8.3 points for Qwen. The Qwen estimate was directional. Sibling answers stayed above 99%.**
  - Context: Prospective stress test with 16 facts and three sequential updates; the paper notes that GLM and Muse gains may include generic prompt-addition effects.
  - Evidence: [b00077-a26105c9a9] “The fact-preserving rule lifts step-3 clean updates on GLM (+28.3 points”; [b00077-a26105c9a9] “Muse (+16.7 points to 100%”; [b00077-a26105c9a9] “directionally on Qwen (+8.3 points”; [b00077-a26105c9a9] “keeping sibling answers above 99%”; [b00266-dd3bba3164] “Mem0 dense stress test (60 profiles, 16 facts, 3 updates”

## Experimental evaluation

### Datasets

- Lichess prospective replay: 598 queries from 200 games; object versus event granularity.
  - Evidence: [b00039-96ae30df43] “Lichess Prospective Replay 598 queries (398 tgt, 200 sib; 200 games) Object vs. event”
- Open Food Facts retrospective revision-diff benchmark: 750 revisions from 109 accounts, plus simulated lossless compaction.
  - Evidence: [b00039-96ae30df43] “Open Food Facts (OFF) Retrospective Revision diffs 750 revisions (109 accounts)”
- Pokémon Showdown retrospective validator benchmark: 27 primary cases and 16 commits, with 54 total cases and 27 commits in the table.
  - Evidence: [b00039-96ae30df43] “Showdown Retrospective Team validator 27 primary / 16 commits (54 / 27 total)”
- Deployed-store panels: Graphiti 56 mapped ConvoMem updates, MemMachine 56 paired cases, and Mem0 154 single-update cases plus 60 stress cases with 180 edits.
  - Evidence: [b00039-96ae30df43] “Graphiti Post hoc Adjudicated map 56 mapped ConvoMem updates”; [b00039-96ae30df43] “MemMachine Confirmatory Adjudicated map 56 paired cases”; [b00039-96ae30df43] “Mem0 editing model Preregistered Exact 154 1-upd (94 OFF, 60 syn.) + 60 stress (180 edits)”
- Synthetic worlds: 169 configurations across 10 seeds, producing 1,690 runs.
  - Evidence: [b00039-96ae30df43] “Synthetic worlds Generated Exact 169 configs × 10 seeds (1,690 runs)”

### Baselines

- No-forget, keyed revoke, FIFO, and utility pruning in synthetic worlds.
  - Evidence: [b00046-27c8165413] “under four policies (Table 2): no-forget, keyed revoke, FIFO (evicting oldest at capacity), and utility pruning”
- No-memory and exact-state controls for natural benchmarks.
  - Evidence: [b00038-997d5b3be8] “run with no-memory and exact-state controls”
- Uncompacted, keep/refuse, delete/expand, and rewrite modes for compaction.
  - Evidence: [b00068-da602705af] “Uncompacted 0.4% 100.0% 0.5% 99.7% 0.4% 100.0% Keep (refuse) 80.5% 88.1% 41.7% 59.1% 9.6% 23.2% Delete (expand) 0.0% 15.4% 0.0% 15.3% 0.0% 13.6% Rewrite (rewrite)”
- Mem0 default, fact-level, and whole-memory instructions.
  - Evidence: [b00262-0919d75ed8] “Mem0 default”; [b00262-0919d75ed8] “Fact-level rule”; [b00262-0919d75ed8] “Whole-memory rule”

### Metrics

- Changed-item outcomes: target accuracy on natural and deployed panels and stale action rate in synthetic worlds.
  - Evidence: [b00034-64029b7ea4] “changed-item outcomes (target accuracy on natural and deployed panels; stale action rate on drifted keys in synthetic worlds)”
- Unchanged-item preservation: sibling accuracy or static-key retention.
  - Evidence: [b00034-64029b7ea4] “unchanged-item preservation (sibling accuracy or static-key retention)”
- Valid collateral: unproposed valid records deleted.
  - Evidence: [b00034-64029b7ea4] “valid collateral (unproposed valid records deleted)”
- Compaction retrieval metrics included stale top-five rate, sibling Recall@5, and bystander Recall@5.
  - Evidence: [b00249-884c9cbae0] “Target R@5 Stale@5 Sibling R@5 (95% CI) Bystander R@5”

### Ablations

- Compaction was evaluated with BM25, TF–IDF cosine, and local 768-dimensional dense embeddings.
  - Evidence: [b00249-884c9cbae0] “BM25 (k1=1.5,b=0.75)”; [b00249-884c9cbae0] “TF–IDF cosine”; [b00249-884c9cbae0] “nomic-embed-text (768-d)”
- Pokémon Showdown used opaque renamed copies and prompt-sensitivity controls.
  - Evidence: [b00059-12cc290ca6] “replicated on opaque renamed copies, Table 12”; [b00276-15c8c826e1] “Verbatim Pokémon Showdown Prompt-Tense Controls”
- The synthetic analysis varied object, event, and association projection while holding keyed revoke fixed.
  - Evidence: [b00226-df95bc5200] “Only projection granularity varies across rows of a world.”

### Negative results

- Graphiti failed snapshot restoration, so its deployed comparison was not completed.
  - Evidence: [b00257-b9df1cea0a] “After restore, fresh Graphiti API sessions reproduced 0/56 frozen record lists”; [b00072-da23708a50] “Because Graphiti failed snapshot restore, this is a single-system result”
- OpenClaw–MemU and Hermes failed their frozen operational canaries and were excluded without retry.
  - Evidence: [b00093-0cb5b23e46] “Two end-to-end agent stacks failed this check and were kept as negative operational results rather than retried until passing”
- The preregistered Mem0 consistency gate was not met because default error rates stayed at 3–30%.
  - Evidence: [b00074-05d110e36c] “Our preregistered consistency gate (>50% Wilson lower bound on every model’s default error rate) was not met because default error rates stayed at 3–30%.”


## Limitations

- Natural benchmark outcomes depend on the authors’ encodings. Lichess prevalence describes square-record encoding, and Showdown stores only one sibling per case.
  - Evidence: [b00087-5b6f7e3bba] “the Lichess prevalence describes our encoding, not every possible store.”; [b00087-5b6f7e3bba] “Each Showdown case stores one sibling, so it understates how much deleting a real format group removes.”
- Open Food Facts targets are catalog revisions rather than verified real-world product changes, and the producer group has 23 accounts.
  - Evidence: [b00087-5b6f7e3bba] “Open Food Facts targets are lasting catalog revisions, not verified changes in the products, and the producer group has only 23 accounts.”
- Hosted models have no fixed revision, public-source training exposure cannot be ruled out, and several intervals are descriptive.
  - Evidence: [b00089-b0640b5ce2] “Hosted models expose no fixed revision”; [b00089-b0640b5ce2] “training exposure cannot be ruled out and their intervals are descriptive.”
- MemMachine uses adjudicated model mappings and lacks a no-deletion arm; Graphiti could not be restored, preventing a general two-system claim.
  - Evidence: [b00089-b0640b5ce2] “without a no-deletion arm, it shows only that deleting derived features beats deleting their source events, not that it beats deleting nothing.”; [b00072-da23708a50] “this is a single-system result”
- The Mem0 stress test has no matched-length neutral-instruction arm, so improvements for GLM and Muse cannot be separated into prompt-addition and rule-content effects.
  - Evidence: [b00091-4f01ee3f96] “We did not run a matched-length neutral-instruction arm”; [b00091-4f01ee3f96] “we cannot separate generic prompt-addition effects from rule content.”
- The compaction experiment uses a deterministic simulator, not a deployed LLM auto-compactor, and the evaluation does not measure replica erasure or later action effects.
  - Evidence: [b00093-0cb5b23e46] “Our compaction experiment uses a deterministic simulator rather than a deployed LLM auto-compactor”; [b00093-0cb5b23e46] “we do not measure how removed history shapes later actions”

## Reproducibility

**Status:** strong

The paper reports a substantial release and detailed provenance logging. Local models are pinned by digest, symbolic rows regenerated cleanly from one commit, and every row logs revision, configuration hash, policy, granularity, seed, and runtime. Reproduction is therefore strong for released, locally executable components but partial for hosted-model results and excluded source datasets.

**Available artifacts**

- Benchmark code
- Frozen configurations
- Results
- Audit and annotation records
- Reproduction scripts
- Pinned fetch scripts
- Hashes and model digests

**Missing pieces**

- ConvoMem and LongMemEval source files are excluded.
- Hosted GLM-5.3 Flash and Muse Spark 1.3 have no immutable revision.
- Hosted annotator sampling parameters were unavailable.
- Earlier exploratory runs are retained but excluded from figures and tables.

## AIDB assessment

- Novelty: High. The paper’s distinctive contribution is the controlled separation of proposal policy from deletion granularity, combined with explicit sibling and collateral accounting.
- Usefulness: High for evaluating agent-memory systems, especially benchmarks that otherwise score only stale-target removal or answer accuracy.
- Confidence: medium
- Recommended action: adopt
- Rationale: The strongest controlled comparisons are internally coherent and reveal large sibling-preservation failures that target-only metrics miss. The evidence is actionable for benchmark design and memory-system audits. Confidence is medium because several headline panels are exploratory or descriptive, deployed-store coverage is incomplete, hosted models lack immutable revisions, and the Mem0 stress improvement is confounded by the absence of a neutral prompt arm.

## Uncertainties

- **How much of the Mem0 dense-stress improvement is caused by the explicit fact-level rule rather than adding any instruction or changing prompt length?** — This determines whether the result supports the specific rule content or only prompt engineering.
  - Evidence: [b00077-a26105c9a9] “Without a neutral-instruction arm, GLM and Muse’s dense-stress gains may reflect prompt addition as well as rule content”
- **Whether the observed granularity effects generalize beyond the selected record encodings and small deployed-store panels.** — Encoding choices determine which facts share a deletion group, and modest panels limit domain breadth.
  - Evidence: [b00087-5b6f7e3bba] “The natural benchmarks cover three sources under encodings we chose.”; [b00089-b0640b5ce2] “the deployed-store panels (56 mapped cases each) are modest natural slices whose large structural effects are cleanly separated but offer limited domain breadth.”
- **Whether source-to-derived deletion behavior would replicate across multiple deployed systems.** — Graphiti failed the restore gate, leaving the strongest deployed dependency result as a single-system finding.
  - Evidence: [b00072-da23708a50] “Because Graphiti failed snapshot restore, this is a single-system result”

## Open questions

- Can an adaptive scope estimator improve the target–sibling–collateral trade-off on unseen natural streams?
- Does source-level provenance preserve retrieval after lossy or LLM-generated compaction?
- Do the Mem0 fact-level gains persist with a matched-length neutral instruction and newer ADD-only releases?
- How should benchmarks evaluate deletion from replicas, logs, backups, and subsequent agent actions?
- Can the benchmark’s conclusions be reproduced with larger and independently encoded deployed-store panels?

## Proposed AIDB experiments

- **Hypothesis:** A matched-length neutral instruction will explain less of the Mem0 dense-stress gain than the fact-level rule itself.
  - Baseline: Mem0 default prompt versus fact-level rule, with an additional neutral instruction matched for length and placement.
  - Primary metric: Step-3 clean-update rate jointly with valid-sibling preservation.
  - Stop condition: Stop if the fact-level rule does not exceed the neutral instruction by at least 5 percentage points in clean-update rate while maintaining sibling preservation at or above 99%.
- **Hypothesis:** An adaptive granularity selector based on measured co-invalidation can reduce stale actions without the collateral explosion observed under fixed association deletion.
  - Baseline: Fixed object and fixed association keyed revoke.
  - Primary metric: Pareto comparison of stale-action rate, valid-sibling retention, and valid collateral per run.
  - Stop condition: Stop if the adaptive selector fails to improve stale-action rate at equal or lower collateral in both a mixed-scope and a group-wide-change test world.
- **Hypothesis:** Source-to-derived provenance will prevent stale retrieval after deletion more reliably than source-only deletion or summary rewriting.
  - Baseline: Source-only deletion, derived-only deletion, and lossless summary rewriting.
  - Primary metric: Stale@5, sibling Recall@5, and valid-feature retention after source updates and deletions.
  - Stop condition: Stop if provenance-aware deletion does not reduce stale@5 while preserving sibling Recall@5 relative to every baseline on a held-out multi-system panel.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:44.595252+00:00`
- Document SHA-256: `b02d2b381c4c7919feaf0f51ba6ad05a2eea18a29be96139162e4857136ac1cd`
- Metadata SHA-256: `d40884a02523b2d65f1144073c0928072fe3675a218a5e4f7c3702d892d85c81`
- Blocks: 289
- Deterministic repair attempts: 0
