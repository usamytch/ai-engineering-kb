# Ask Once, Answer Many: Rethinking Shared Memory for Multi-User Agents Across Organizational Silos

## Executive summary

The paper proposes Verified Joint Inquiry (VJI), separating broad shared acquisition into Shared Receipt Memory (L1) from deterministic, fail-closed per-user views (L2). On 47 development-disjoint PeopleJoin-QA organizations with one query per turn, VJI improves over batch individual planning by +9.31 pp (p=0.0006), with replication across runs, payload fees, and a second model family. Routing reduces cataloged exposure by 75.7% over raw forwarding and improves adversarial safe-accuracy, with zero false deliveries in the reported certificate and fuzzing audits. The gains narrow with three queries per turn or relaxed budgets and reverse on wide-table multi-query Siloed-BIRD. The main validity threats are synthetic/offline evaluation, planner compromise, substantial open-semantic disclosure, and dependence on tight caps and shared-table overlap.

## Problem

**Statement.** Multi-user agents must answer concurrent requests from colleagues’ private structured records while limiting interruptions and preventing unrelated peer data from entering each user’s working memory. The paper frames this as an acquisition-time problem: “what the agent acquires first bounds which co-batched questions remain answerable later.”

**Why it matters.** Coarse single-task acquisition can discard records needed by other users, while raw forwarding of shared receipts can expose peer secrets. The paper reports that “raw forwarding exposes peer secrets in 50.88% of answerable contexts.”

**Scope.** The study evaluates VJI for structured colleague receipts, budgeted schema discovery, and isolated synthesis on PeopleJoin-QA and Siloed-BIRD. It explicitly does not replace holder-side authorization: “VJI certifies declaration-to-view equivalence rather than demand minimality (§5.4) or RBAC.”

## Method

VJI uses one joint planner to issue shared acquisition queries and per-task demands, stores structured replies in L1, and derives isolated L2 views through a deterministic relational gate. The gate attaches certificates and fails closed when equivalence cannot be proven. The architecture is summarized as “decouples shared acquisition from isolated working memory.”

### Key components

- Joint planner πJ reads pending questions, schemas, receipt summaries, mounted-view summaries, remaining budget, and diagnostics; it emits structured actions including DISCOVER, ASK, cache claims, and task readiness. Evidence: “πJ emits one structured JSON action choosing among four memory operations.”
- Shared Receipt Memory stores pooled colleague receipts, while Task-Scoped Working Memory contains per-task views. Evidence: “Shared Receipt Memory (L1) holds pooled colleague receipts ℛ, Task-Scoped Working Memory (L2) holds isolated per-task views 𝒱i.”
- The Route gate admits exact reuse, projections, conditioned filters, keyset operations, and aggregate selection or rollup under static and runtime guards. Evidence: “Every write into a user’s L2 working memory passes through Route.”
- Certificates record transform metadata, proof parameters, cell counts, and four truncated SHA-256 digests. Evidence: “Each committed L2 view V is accompanied by an immutable DeliveryCertificate.”
- Unproven demands return diagnostics and do not receive raw receipts. Evidence: “Route fails closed, returns an UNPROVEN diagnostic to diag so πJ can replan, and enforces zero raw fallback.”

### Assumptions

- The acquisition and routing substrate is trusted, while per-user synthesizers may be leaky. Evidence: “a trusted acquisition and routing substrate serves potentially leaky per-user synthesizers.”
- Operational equivalence of a delivered view is the verification target, not authorization or demand minimality. Evidence: “VJI certifies declaration-to-view equivalence rather than demand minimality (§5.4) or RBAC.”
- Online routing operates over cached receipts rather than live holder databases. Evidence: “online memory derivation runs entirely over cached L1 receipts.”

## Main claims

- **VJI reframes shared memory as an upstream acquisition problem under attention budgets, because lossy write-time coarsening cannot be repaired by downstream retrieval.**
  - Evidence: [b00006-978083afa8] “shared memory begins upstream, because what the agent acquires first bounds which co-batched questions remain answerable later.”; [b00031-355038b539] “Lossy coarsening at write time, such as collecting only a scalar headcount instead of city and salary records needed by a peer, cannot expand the set of recoverable tasks”
- **VJI separates broad acquisition from narrow delivery using a deterministic, fail-closed gate with auditable equivalence certificates.**
  - Evidence: [b00008-9872b50799] “a fail-closed deterministic memory gate derives each L2 view via exact reuse or certified single-table transforms without an LLM”; [b00079-0c7b2a3037] “Each committed L2 view V is accompanied by an immutable DeliveryCertificate recording the transform label, proof parameters, cell counts, and four 64-bit truncated SHA-256 digests”
- **The principal accuracy benefit is conditional on tight query caps and overlapping shared-table demands.**
  - Evidence: [b00131-e901199bac] “Under tight single-query caps, upstream joint acquisition improves accuracy across 47 organizations”; [b00135-e35da8ae63] “Third, our gains depend on tight per-turn query caps and shared-table demand overlap.”
- **The isolation mechanism improves cataloged privacy outcomes but does not solve authorization or planner compromise.**
  - Evidence: [b00118-338964dcb5] “Verified Routing adds row filtering and aggregate derivation, cutting cataloged exposure by 75.7% over Raw Forwarding”; [b00200-4a5fc3fcb9] “A fully compromised planner that declares all L1 receipts raises exposure to 81.25%”

## Results

- **At one query per turn, VJI achieved a +9.31 percentage-point advantage over batch individual planning across all 47 eligible organizations, with p=0.0006.**
  - Context: This is the strongest pooled accuracy comparison and uses the same shared-cache setting described by the authors.
  - Evidence: [b00100-71708d2730] “across all 47 eligible organizations (+9.31 pp, p=0.0006).”; [b00003-e4e80babc9] “Across 47 development-disjoint PeopleJoin-QA organizations at one query per turn, VJI beats batch individual planning on the same shared cache by +9.31 pp (p=0.0006)”
- **The primary m=1 gain was replicated across three runs, payload fees, and DeepSeek-V4.1-Flash: +8.46±0.81 pp across runs, +12.89 pp and +11.33 pp under two fees, and +7.81 pp on the second model family.**
  - Context: The paper reports consistency, but the second model family was run once, limiting replication strength across models.
  - Evidence: [b00100-71708d2730] “The lead holds across three runs (+8.46±0.81 pp)”; [b00102-927864348e] “VJI keeps leads of +12.89 pp at αcell=0.005 and +11.33 pp at αcell=0.015”; [b00104-d36ae69086] “deepseek-flash beats Batch Individual by +7.81 pp (p=0.0475, Table 3)”; [b00135-e35da8ae63] “The second model family (deepseek-flash) was run once without multi-run replication.”; [b00014-9fb7daa2c7] “At m=1, VJI beats batch individual planning”
- **On identical frozen receipts, Verified Routing reduced cataloged exposure by 75.7% relative to raw forwarding and improved adversarial safe-accuracy over Column Projection by +8.85 pp.**
  - Context: This isolates downstream routing from acquisition by replaying identical receipts.
  - Evidence: [b00118-338964dcb5] “On identical frozen receipts, Raw Forwarding exposes 50.88% of answerable tasks. Verified Routing adds row filtering and aggregate derivation, cutting cataloged exposure by 75.7% over Raw Forwarding”; [b00118-338964dcb5] “beating Column Projection by +8.85 pp in adversarial safe-accuracy (pHolm=0.0015).”
- **The full verifier reported zero false deliveries across 5,575 empirical certificates and 25,007 admitted fuzzing certificates from 62,500 fuzzing pairs, with 40.01% fuzzing acceptance.**
  - Context: These are certificate-level operational checks, not evidence that the broader threat model is secure.
  - Evidence: [b00122-58e72ad8e1] “The full verifier certifies 96.06% of natural demands here, and issues 5,575 empirical certificates across all 1,226 audited executions plus 25,007 admitted fuzzing certificates (40.01% acceptance) with zero false deliveries.”; [b00183-b626bfce16] “The 62,500 differential fuzzing pairs comprise two deterministic seeded suites”
- **The main negative boundary is wide-table multi-query Siloed-BIRD: at m=3, VJI scored 36.11% versus 41.67% for batch individual planning, while at m=1 it scored 34.72% versus 33.33%. The lead also attenuated to +2.34 pp when the budget rose from 8 to 12 without free follow-ups.**
  - Context: These results qualify the main claim and show that the method is not uniformly superior across regimes.
  - Evidence: [b00113-aabf4854ed] “On wide-table BIRD-18, wide schemas and 4 KB chunk fees coincide with VJI trailing at m=3 (36.11% vs. 41.67%), while tightening to m=1 removes the deficit (34.72% vs. 33.33%).”; [b00113-aabf4854ed] “Without free follow-ups, raising B from 8 to 12 attenuates the lead to +2.34 pp (p=0.4332).”

## Experimental evaluation

### Datasets

- PeopleJoin-QA: 47 eligible development-disjoint organizations; PJ32 contains 256 tasks and PJ15 contains 120 tasks.
  - Evidence: [b00089-647afc855c] “We test all 47 eligible development-disjoint PeopleJoin-QA organizations”; [b00089-647afc855c] “The 47 organizations split into a 32-org primary suite (PJ32: 256 tasks, 226 answerable) and a 15-org holdout (PJ15: 120 tasks, 114 answerable).”
- Siloed-BIRD: 11 databases, 22 windows, with 18 unseen windows after excluding 4 development windows.
  - Evidence: [b00089-647afc855c] “Siloed-BIRD partitions 11 databases across 4 to 8 colleagues into 22 windows (176 tasks). Excluding 4 inspected development windows yields 18 unseen windows (BIRD-18, 144 tasks).”

### Baselines

- Batch Individual, Syntactic Merge, Sequential Shared/Equal, Prompt Minimization, Raw Forwarding, and Column Projection are evaluated under controlled shared environments or frozen receipts.
  - Evidence: [b00091-a8e0bad249] “All methods share identical environments, discovery gates, billing, and isolated synthesizers”; [b00091-a8e0bad249] “For downstream isolation (Table 4), we freeze receipts from online Raw Forwarding and compare Raw Forwarding, static Column Projection”

### Metrics

- Execution accuracy, adversarial safe-accuracy, L2 exposure, terminal leakage, cost, planner calls, L1 replay coverage, and L2 cell volume.
  - Evidence: [b00033-decc81c64f] “We measure L2 exposure P⁡(E)=𝔼⁡[Ei], terminal leakage TLR=𝔼⁡[Li], conditional leakage P⁡(L=1∣E=1), and Joint Safe-Accuracy”
- Statistical tests are two-sided exact sign-flip permutation tests clustered by organization or database, with Holm-Bonferroni correction over six pre-specified hypotheses.
  - Evidence: [b00093-c6b8999cee] “All p-values use two-sided exact sign-flip permutation tests clustered by organization or database, and pHolm applies Holm-Bonferroni correction (Holm, 1979) over six pre-specified hypotheses (Appendix C).”

### Ablations

- Joint planning versus deterministic rule merging, with the V×R router held fixed.
  - Evidence: [b00116-f8a7d72553] “Holding V×R fixed, VJI beats Syntactic Merge by +7.42 pp (pHolm=0.0046) with 76.4% fewer planner calls”
- Downstream isolation compares raw forwarding, column projection, and verified routing on identical receipts.
  - Evidence: [b00118-338964dcb5] “On identical frozen receipts, Raw Forwarding exposes 50.88% of answerable tasks.”
- Verifier guard tiers remove containment, source completeness, and other safety guards.
  - Evidence: [b00122-58e72ad8e1] “w/o Containment and + Containment cause 13 and 11 silent false deliveries.”

### Negative results

- At m=3, VJI trails batch individual planning on BIRD-18 and the gap narrows when budgets relax.
  - Evidence: [b00113-aabf4854ed] “VJI trailing at m=3 (36.11% vs. 41.67%)”; [b00113-aabf4854ed] “raising B from 8 to 12 attenuates the lead to +2.34 pp (p=0.4332).”
- Open-semantic adversarial disclosure remains substantial, and VJI does not outperform narrower acquisition on that dimension.
  - Evidence: [b00134-ff82bdac0a] “Under open-semantic auditing, adversarial disclosure remains substantial and VJI does not outperform narrower acquisition.”


## Limitations

- The evaluation uses public synthetic or academic relational benchmarks rather than private workplace deployments, and collaboration is evaluated offline.
  - Evidence: [b00137-86ca4471c3] “All experiments use public academic benchmarks: PeopleJoin-QA (synthetic multi-user organizational workspaces) (Jhamtani et al., 2025) and BIRD (public relational databases) (Li et al., 2023).”; [b00134-ff82bdac0a] “our attention budgets and single-turn probes evaluate collaboration offline”
- L1 pools wider receipts and the router enforces equivalence rather than authorization; planner compromise can expose pooled records.
  - Evidence: [b00133-0ab95da467] “VJI pools wider colleague receipts in a trusted L1 store (+58.1% L1 cells over Batch Individual on PJ32).”; [b00133-0ab95da467] “production deployment requires orthogonal holder-side access control.”; [b00200-4a5fc3fcb9] “A fully compromised planner that declares all L1 receipts raises exposure to 81.25%”
- Open-semantic leakage remains a material threat, and the primary catalog metric misses free-form disclosures.
  - Evidence: [b00134-ff82bdac0a] “our primary privacy metric measures cataloged data minimization and misses free-form disclosures.”; [b00110-1c3b031101] “VJI (Ours, online) 53.54 38.50 61.06 31.42”
- The second model family lacks multi-run replication, and performance reverses on wide-table multi-query schemas.
  - Evidence: [b00135-e35da8ae63] “The second model family (deepseek-flash) was run once without multi-run replication.”; [b00135-e35da8ae63] “Wide-table Siloed-BIRD reverses under multi-query chunk fees”

## Reproducibility

**Status:** partial

The protocol and many implementation controls are described in detail, including software versions, prompts, budgets, seeds, and test counts. However, the supplied document does not establish availability of the code, data bundle, or runnable experiment package, so end-to-end reproduction is only partially supported.

**Available artifacts**

- The supplied text describes a standalone verification script with router unit tests, 36 SQLite regression tests, and independent statistical recomputation.
- The paper states that deterministic seeded fuzzing suites and fixed seeds were used for cluster bootstrap confidence intervals.

**Missing pieces**

- No repository, code URL, anonymized outcome bundle, prompts as separate files, or benchmark release artifact is supplied in the document input.
- The paper does not state that the full end-to-end experimental implementation is publicly released.

## AIDB assessment

- Novelty: The paper combines joint cross-user acquisition with deterministic relational view derivation and certificate-based fail-closed routing, targeting an upstream acquisition bottleneck together with downstream privacy isolation.
- Usefulness: Potentially high for multi-user retrieval systems with structured sources, tight per-turn query budgets, and overlapping demands. The method is less compelling where multi-query turns, wide tables, relaxed budgets, or strong holder-side authorization dominate.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled comparisons, frozen-receipt isolation tests, replication, and verifier ablations provide substantial evidence. Confidence is moderated by the offline synthetic setting, planner-compromise exposure, open-semantic leakage, and regime reversals.

## Uncertainties

- **How well VJI transfers to live organizations with human colleagues, changing schemas, and multi-turn interaction is unresolved.** — The reported collaboration evaluation is offline and single-turn, so operational interruption costs and adaptive attacks may differ.
  - Evidence: [b00134-ff82bdac0a] “motivating live human studies and multi-turn jailbreak evaluations.”
- **The extent to which broader L1 pooling increases semantic disclosure relative to narrower acquisition is not resolved by cataloged metrics.** — The paper reports a trade-off in which more pooled cells improve acquisition but can increase open-semantic disclosure.
  - Evidence: [b00120-50dc3f4e56] “Against narrower acquisition, Batch Individual pools fewer L1 cells (1,987 vs. 3,141, +58.1% for VJI)”; [b00134-ff82bdac0a] “Under open-semantic auditing, adversarial disclosure remains substantial and VJI does not outperform narrower acquisition.”
- **Whether the planner can be secured independently of VJI’s routing certificate is unresolved.** — A compromised planner can declare broad receipt access even when the router correctly enforces declaration-to-view equivalence.
  - Evidence: [b00200-4a5fc3fcb9] “protecting against planner compromise requires organizational access control orthogonal to VJI.”

## Open questions

- Can holder-side row-level authorization and VJI’s L1-to-L2 routing be composed without sacrificing the measured acquisition gains?
- How does performance change under live multi-turn human collaboration and adaptive jailbreaks?
- Can the planner reduce over-declaration and support cross-silo joins or partial aggregates without weakening fail-closed guarantees?
- What is the performance and safety profile on smaller open-weight models and wider, less overlapping schemas?

## Proposed AIDB experiments

- **Hypothesis:** Adding holder-side authorization to VJI will preserve most m=1 accuracy gains while reducing exposure under planner compromise.
  - Baseline: VJI with the current trusted L1 and no orthogonal holder-side authorization; include the fully compromised planner condition.
  - Primary metric: Joint Safe-Accuracy together with cataloged and open-semantic exposure under benign and compromised-planner probes.
  - Stop condition: Stop if authorized routing lowers execution accuracy by more than 5 percentage points or fails to reduce compromised-planner exposure relative to the current condition.
- **Hypothesis:** A demand-minimizing planner will reduce open-semantic disclosure without materially reducing answerability.
  - Baseline: Current VJI joint planner using its existing per-task demand declarations.
  - Primary metric: Online execution accuracy and dual-family open-semantic safe-accuracy, with L1 cell volume as a secondary metric.
  - Stop condition: Stop if accuracy decreases by more than 2 percentage points without an improvement of at least 5 percentage points in open-semantic safe-accuracy.
- **Hypothesis:** VJI’s advantage disappears or reverses as query capacity and table width increase, while routing retains its isolation benefit.
  - Baseline: Batch Individual and VJI at m=1, m=3, and higher caps across narrow and wide schemas with matched budgets and fees.
  - Primary metric: Accuracy difference between VJI and Batch Individual, plus cataloged exposure and L2 cell volume for frozen-receipt routing.
  - Stop condition: Stop after a pre-registered grid shows no interaction between query cap, schema width, and acquisition advantage, or if verified routing introduces false deliveries.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:42.627117+00:00`
- Document SHA-256: `ea186335660f6024d948a939a792ed1ed74272e221efc2ef62a639ab1ccf1084`
- Metadata SHA-256: `dedb51307d6a7d8c0a56c557f853eb384a0d2fb44cffe2258980defc736018f0`
- Blocks: 213
- Deterministic repair attempts: 0
