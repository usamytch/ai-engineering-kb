# Note to Self: Grounded Entity Memory for Conversational ASR

## Executive summary

The paper introduces hypothesis-written memory (HWM), a read–retrieve–write mechanism that stores entities extracted from a frozen speech–LLM’s own ASR hypotheses and retrieves them acoustically as soft tokens. On TRADE, HWM improves every reported no-context cell across Fisher, AgentCalls, streaming Fisher, and unseen TEDLIUM, while hypothesis-text feedback, shallow fusion, and past-audio concatenation are ineffective or harmful. It transfers to frozen Canary-Qwen-2.5B, although gains are weaker on AgentCalls and uncertain on Earnings22. The evidence supports latent acoustic retrieval and learned injection as the central contributors. Main threats are single-seed training, reliance on proprietary AgentCalls data, limited streaming-noise evaluation, and unresolved pronunciation-adaptation claims.

## Problem

**Statement.** The paper addresses open-world conversational ASR, where important entities emerge during a call and are unavailable as a trusted vocabulary or transcript history. It proposes HWM to write entities from the recognizer’s own hypotheses and retrieve them from projected audio in the recognizer’s shared text–audio embedding space.

**Why it matters.** The paper argues that entities such as names, medications, and account identifiers have high task value but are likely to be missed, while existing text-context methods require curated vocabulary or accurate prior transcripts. This makes deployable adaptation without ground truth important for conversational recognition.

**Scope.** The study evaluates a frozen TRADE speech–LLM on Fisher, AgentCalls, Earnings22, and TEDLIUM in batch, clean/noisy, and selected streaming settings, then reproduces the read–retrieve–write ladder on frozen Canary-Qwen-2.5B. Pronunciation adaptation is discussed but not isolated experimentally.

## Method

HWM attaches trained read and retrieval modules to a frozen recognizer. Hypothesis-derived entities populate a bounded store; an acoustic retrieval head scores stored subwords against current audio; selected entries are transformed into soft decoder tokens and prepended to the recognizer input. The same mechanism supports batch and chunk-streaming inference.

### Key components

- A lexical extractor writes content terms from decoded hypotheses into a recency-bounded entity store. Evidence: “the system processes a conversation in order, and after decoding utterance t it updates the store from its own hypothesis” (b00048-466c3a708c).
- A read adaptor mean-pools frozen LLM subword embeddings and maps each entity to a learned soft token. Evidence: “a two-layer adaptor (3.2M parameters, the only trained component at this stage) maps the pooled embedding to a soft token” (b00034-258c780076).
- A retrieval head performs per-subword acoustic matching over decoder-consumed audio frames and selects top-K entries. Evidence: “Every stored subword is matched against every audio frame by cosine similarity” (b00038-d33f634331).
- The primary implementation trains 4.5M parameters while freezing the backbone; the optional tuned-text control raises this to at most 7.7M. Evidence: “The memory pathway trains 4.5M parameters (≤7.7M with the tuned-text control adaptor of §3.5), leaving all backbone weights frozen.” (b00012-2f4fa6271f).
- The deployable loop uses no ground-truth context at inference and can operate in streaming mode. Evidence: “HWM requires neither a preknown vocabulary nor ground-truth prior turns” (b00011-9ca172a448).

### Assumptions

- The frozen recognizer exposes text embeddings, acoustic-frame embeddings, a continuous prepended-input interface, and a native differentiable ASR objective. Evidence: “We require only that it accept a prepended sequence of continuous embeddings and that its native differentiable ASR objective train the added modules.” (b00031-adacb01572).
- The paper treats entity extraction from hypotheses as sufficient to populate useful memory; it explicitly acknowledges that entities never decoded cannot be stored. Evidence: “HWM cannot store an entity that the recognizer never decodes” (b00089-ac6771045a).
- The reported primary comparisons rely on one training seed per backbone, with uncertainty estimated through paired bootstrap rather than repeated training. Evidence: “our training runs use a single seed per backbone” (b00056-f2e2d2fe31).

## Main claims

- **HWM is intended as an open-vocabulary contextualization mechanism that adapts a frozen recognizer from its own hypotheses rather than a pre-specified vocabulary or trusted transcript.**
  - Evidence: [b00011-9ca172a448] “Thus HWM requires neither a preknown vocabulary nor ground-truth prior turns.”; [b00029-01e9923961] “In deployment, the store is self-written and the recognizer remains frozen.”
- **The learned latent memory channel, rather than merely the entity inventory, is presented as the main source of improvement.**
  - Evidence: [b00067-756035d357] “feeding HWM’s exact injected entries as tuned prompt text (Table 3) yields 10.52/14.33 on Fisher (≈floor) and 14.82/25.00 on AgentCalls (worse than floor)”; [b00067-756035d357] “confirming that the latent memory channel—not merely the entity list—drives the gain.”
- **The paper’s strongest positive interpretation is that HWM acts as a conversation-level conditioner, not only as lexical biasing.**
  - Evidence: [b00067-756035d357] “Thus memory acts as a conversation-level conditioner rather than only a lexical biaser.”; [b00159-4bb1b32d58] “HWM lowers B-WER on Fisher (→5.97 clean, →9.26 10 dB) and AgentCalls (→11.10 clean, →23.76 10 dB)”
- **The method is reported to transfer across a structurally different frozen speech–LLM, but the transfer is not uniformly strong.**
  - Evidence: [b00082-242e916a48] “We show the method generalizes across speech–LLMs by instantiating the same interface on Canary-Qwen-2.5B”; [b00083-4f656c46cd] “Earnings22 is a weak boundary case: point estimates improve slightly”

## Results

- **On the unified TRADE checkpoint, HWM improves over the no-context floor in all four clean/noisy in-genre cells: Fisher WER changes from 10.40 to 9.04 clean and from 14.14 to 12.07 at 10 dB; AgentCalls changes from 12.00 to 11.28 clean and from 22.93 to 21.94 at 10 dB. The paper reports conversation-level p<0.001 for all these comparisons.**
  - Context: Deployable HWM with a store written from the recognizer’s own hypotheses.
  - Evidence: [b00064-5684e2d144] “HWM reduces Fisher WER from 10.40 to 9.04 clean (−1.36) and from 14.14 to 12.07 at 10 dB (−2.07)”; [b00064-5684e2d144] “on AgentCalls it reduces 12.00 to 11.28 (−0.72) and 22.93 to 21.94 (−0.99, all conversation-level p<0.001).”
- **HWM improves chunk-streaming Fisher recognition at both reported lookaheads. Relative to streaming floors of 15.89 and 16.12, HWM reaches 11.28 and 11.77, corresponding to 27.0–29.0% relative WER reduction and recovery of 76–84% of the chunking penalty; the streaming differences are reported as p<0.001.**
  - Context: TRADE streaming evaluation on clean Fisher speech.
  - Evidence: [b00074-de1502f7e9] “No context (floor) 10.40 15.89 16.12”; [b00074-de1502f7e9] “HWM [D] 9.04 11.28 11.77”; [b00075-01d6a5a1d1] “HWM cuts streaming WER by 27.0–29.0% relative to each streaming floor (−4.61 at 960 ms, −4.35 at 640 ms, p<0.001), recovering 76–84% of the chunking penalty”
- **On unseen-genre TEDLIUM, HWM lowers WER from 3.94 to 3.44 clean and from 4.94 to 4.23 at 10 dB. The reported change for 640 ms streaming is −0.89. All three comparisons have p<0.001 over 15 talks.**
  - Context: TEDLIUM is excluded from adaptor training and is used as the cross-genre transfer probe.
  - Evidence: [b00080-ec08a6eb1f] “Fisher AgentCalls Earn22 TEDLIUM no context 10.40 / 14.14 12.00 / 22.93 11.40 / 13.66 3.94 / 4.94 HWM [D] 09.04 / 12.07 11.28 / 21.94 10.69 / 13.36 3.44 / 4.23”; [b00077-a395310bc8] “on unseen-genre TEDLIUM, HWM lowers WER significantly (−0.50 clean, −0.71 at 10 dB, −0.89 at 640 ms streaming; all p<0.001 over 15 talks).”
- **On frozen Canary-Qwen-2.5B, HWM improves all eight point estimates, with statistically significant paired-bootstrap improvements on Fisher, AgentCalls, and TEDLIUM, but not on Earnings22 at the recording level. For example, TEDLIUM changes from 03.91 to 3.43 clean and from 05.00 to 4.55 at 10 dB, whereas Earnings22 confidence intervals cross zero.**
  - Context: Offline reproduction with a different tokenizer, decoder, data pipeline, and native ASR objective.
  - Evidence: [b00083-4f656c46cd] “On Fisher, AgentCalls, and TEDLIUM, Read, Retr., and HWM all significantly outperform the floor under paired bootstrap (p<0.01 at both conversation/talk and utterance level).”; [b00083-4f656c46cd] “On TEDLIUM, HWM lowers WER from 3.91 to 3.43 clean and from 5.00 to 4.55 at 10 dB.”; [b00085-f5d5532265] “Earnings22 clean 11.02 10.84 10.90 10.89 −0.14​[−0.26,+0.03] 10 dB 13.55 13.38 13.17 13.44 −0.11​[−0.24,+0.07]”; [b00085-f5d5532265] “TEDLIUM clean 03.91 03.29 03.27 3.43 −0.48∗​[−0.91,−0.07] 10 dB 05.00 04.48 04.38 4.55 −0.45∗​[−0.79,−0.16]”
- **When agent-side turns are legitimately known, the co-trained agent-text arm improves unified-checkpoint AgentCalls HWM from 11.28 to 10.60 clean and from 21.94 to 20.07 at 10 dB, with p<0.001.**
  - Context: This is a conditional deployment setting, not a fully open-world user-only setting.
  - Evidence: [b00072-6f971c7a3b] “agenttext (HWM user memory plus known agent turns via tuned text) lowers WER from 11.28 to 10.60 clean (Δfloor=−1.40, p<0.001) and from 21.94 to 20.07 at 10 dB (Δfloor=−2.85, p<0.001)”

## Experimental evaluation

### Datasets

- Training uses a six-genre mix: Fisher, real agent–patient calls, conversational web video, Earnings22, GigaSpeech, and AMI.
  - Evidence: [b00054-6f87c82540] “a unified six-genre checkpoint is trained on Fisher (Cieri et al. 2004), real agent–patient calls, conversational web video (Li et al. 2023), Earnings22 (Del Rio and others 2022), GigaSpeech (Chen et al. 2021), and AMI”
- Evaluation includes held-out Fisher, disjoint AgentCalls, held-out Earnings22 recordings, and unseen-genre TEDLIUM; clean and 10 dB SNR are evaluated, while streaming is evaluated on clean speech.
  - Evidence: [b00054-6f87c82540] “We evaluate on held-out Fisher (78 conversations, 12,000 utterances, 12.71 h utterance audio)”; [b00054-6f87c82540] “AgentCalls (582 calls, 16,000 utterances, 14.95 h utterance audio”; [b00054-6f87c82540] “TEDLIUM (Hernandez et al. 2018) (15 talks, 1,155 utterances), a genre excluded from adaptor training.”; [b00054-6f87c82540] “chunked streaming is evaluated on clean speech (noisy streaming is left to future work).”
- A cross-backbone evaluation uses public frozen Canary-Qwen-2.5B in offline mode.
  - Evidence: [b00082-242e916a48] “Canary-Qwen is trained offline-only (no streaming mode)”

### Baselines

- The no-context frozen recognizer is the floor; ground-truth store, retrieved ground-truth store, tuned text, raw/adapted hypothesis text, shallow fusion, past-audio multi-utterance decoding, and joint memory/text arms provide controls or references.
  - Evidence: [b00055-73793c12d7] “Every comparison is bracketed by a no-context baseline (the floor) and ground-truth references”; [b00055-73793c12d7] “GT-store memory feeds the read pathway the full ground-truth entity inventory; retrieved memory selects from a ground-truth store”

### Metrics

- Primary recognition metric: WER and ΔWER relative to the no-context floor; significance uses paired bootstrap with 10k resamples at conversation or recording level.
  - Evidence: [b00056-f2e2d2fe31] “We report WER and ΔWER relative to the no-context floor”; [b00056-f2e2d2fe31] “uncertainty is quantified via paired bootstrap (10k resamples) at the conversation or recording level”
- Additional metrics include relative WER reduction, retained ground-truth-store gain, write precision/recall, retrieval recall@32, biased-word and unbiased-word WER, entity accuracy, and decode cost.
  - Evidence: [b00146-704696c011] “We report WER and, for memory arms, the fraction of the GT-store gain retained”; [b00064-5684e2d144] “write precision (against reference E​x​t​(⋅) terms) remains 0.94 clean / 0.90 at 10 dB on Fisher”

### Ablations

- The paper ablates injection channel, hypothesis-text feedback, shallow fusion, matched-content tuned text, extractor choice, memory capacity, candidate pool size, past-audio decoding, known agent turns, and positive-set construction.
  - Evidence: [b00054-6f87c82540] “We evaluate the method along four axes: context availability (from ground truth to retrieval from a ground-truth-written store to HWM), injection channel (prompt text, tuned text, soft-token memory, and trie-based shallow fusion), generalization across genre distance, and transfer”; [b00070-dfb58040eb] “past-audio multi-utterance decoding (≤28 s causal prefix), matched-content tuned text, BERT-NER swap (clean), and 128-entry / 128-candidate memory”

### Negative results

- Raw and adapted hypothesis-text feedback does not reliably improve over the floor and degrades several conditions.
  - Evidence: [b00065-daafe388cf] “Neither text route improves significantly over the floor.”; [b00065-daafe388cf] “Raw feedback degrades AgentCalls”
- Past-audio multi-utterance decoding worsens WER everywhere because deletions on long prefixes outweigh reduced substitutions.
  - Evidence: [b00069-7703e9cd52] “decoding each utterance together with preceding turns’ audio (≤28 s causal prefix on the same frozen TRADE floor, keeping current-turn tokens) raises WER everywhere”; [b00069-7703e9cd52] “past audio reduces substitutions but increases deletions of the final turn.”
- Shallow fusion recovers little of HWM’s gain, and matched-content text injection fails to transfer the latent-memory improvement.
  - Evidence: [b00066-223b51161f] “Shallow fusion recovers little of the memory gain”; [b00067-756035d357] “feeding HWM’s exact injected entries as tuned prompt text (Table 3) yields 10.52/14.33 on Fisher (≈floor) and 14.82/25.00 on AgentCalls (worse than floor”
- On Canary-Qwen-2.5B, text context causes catastrophic insertion-heavy failure, and Earnings22 is a weak boundary case with confidence intervals crossing zero.
  - Evidence: [b00082-242e916a48] “injecting text context causes catastrophic insertion-heavy failure”; [b00083-4f656c46cd] “recording-level CIs (n=6) cross zero”


## Limitations

- Most experiments use one primary backbone and include proprietary AgentCalls data, limiting independent verification and breadth of architectural evidence.
  - Evidence: [b00087-c24be66b8f] “Most experiments use one primary backbone (TRADE) and proprietary data (AgentCalls)”
- Training variance is not measured across multiple seeds.
  - Evidence: [b00087-c24be66b8f] “Reported results come from a single training run per backbone”
- Noisy streaming, multi-seed variance, and isolated pronunciation adaptation remain untested.
  - Evidence: [b00087-c24be66b8f] “measuring multi-seed training variance, testing noisy streaming, and isolating pronunciation adaptation from lexical recurrence remain future work.”
- The memory cannot recover entities absent from the recognizer’s hypotheses, and recency-based eviction can remove entities that recur later.
  - Evidence: [b00089-ac6771045a] “HWM cannot store an entity that the recognizer never decodes”; [b00089-ac6771045a] “17% of evicted Fisher entries at C=128 recur later”
- AgentCalls contains sensitive proprietary speech, and only aggregate metrics are reported.
  - Evidence: [b00091-a5bfc318fd] “AgentCalls contains sensitive agent–patient speech and is proprietary. We report only aggregate metrics”

## Reproducibility

**Status:** partial

The methodological description and reported controls are detailed enough to understand and partially reproduce the experimental design, but independent end-to-end reproduction is constrained by proprietary data, absent multi-seed validation, and no explicitly supplied implementation artifacts.

**Available artifacts**

- The supplied document specifies model interfaces, training stages, learning rate, step counts, data splits, evaluation arms, significance procedures, and several ablations.
- The paper identifies public datasets and a public frozen Canary-Qwen-2.5B reproduction.

**Missing pieces**

- AgentCalls is proprietary and cannot be independently reconstructed from the supplied material.
- No multi-seed results are reported.
- The supplied blocks do not provide released code, trained checkpoints, exact preprocessing artifacts, or complete per-cell appendix contents beyond the extracted tables.
- No noisy streaming evaluation is provided.

## AIDB assessment

- Novelty: High within the supplied evidence: the paper combines self-written hypothesis memory, acoustic retrieval, and learned soft-token injection in a frozen speech–LLM interface for open-vocabulary conversational ASR.
- Usefulness: High for deployable conversational ASR when recurring entities matter and ground-truth context is unavailable. The strongest evidence is consistent improvement over the no-context floor across batch, streaming, noise, unseen genre, and a public frozen recognizer.
- Confidence: medium
- Recommended action: read
- Rationale: The controlled comparisons support the claimed mechanism, especially the failure of matched-content text and shallow fusion and the success of learned memory. Confidence is reduced by single-seed training, proprietary AgentCalls data, incomplete pronunciation isolation, and the weak Canary-Qwen Earnings22 result.

## Uncertainties

- **The extent to which HWM adapts to pronunciation variation rather than recurring lexical content is unresolved.** — A central motivation is acoustic grounding, but the paper states that pronunciation adaptation is not isolated experimentally.
  - Evidence: [b00012-2f4fa6271f] “isolating pronunciation adaptation and storing acoustic payloads remain future work.”
- **The robustness of reported gains to training randomness is unknown.** — A single seed per backbone cannot establish variance across independently trained models.
  - Evidence: [b00087-c24be66b8f] “Reported results come from a single training run per backbone”
- **The method’s behavior under noisy streaming conditions is unknown.** — Streaming claims are based on clean speech, while noise is important for real conversational deployment.
  - Evidence: [b00054-6f87c82540] “chunked streaming is evaluated on clean speech (noisy streaming is left to future work).”
- **The public-backbone transfer boundary is not fully characterized.** — Earnings22 on Canary-Qwen has point improvements but non-significant recording-level confidence intervals.
  - Evidence: [b00083-4f656c46cd] “Earnings22 is a weak boundary case: point estimates improve slightly”; [b00085-f5d5532265] “10 dB 13.55 13.38 13.17 13.44 −0.11​[−0.24,+0.07]”

## Open questions

- How much of HWM’s gain remains when entity recurrence is controlled separately from speaker, accent, and pronunciation variation?
- How stable are the gains across multiple training seeds and additional frozen speech–LLM architectures?
- Can confidence-aware writing, entity consolidation, or acoustic payloads reduce write errors and recency eviction?
- How does HWM perform under noisy chunk-streaming inference?
- What is the deployment trade-off between store capacity, retrieval budget, and memory contamination over very long calls?

## Proposed AIDB experiments

- **Hypothesis:** HWM’s advantage is partly due to acoustic grounding and should persist when the same entity is repeated with controlled pronunciation variation, whereas matched-content text should not show the same robustness.
  - Baseline: No-context floor, matched-content tuned text, ground-truth-store memory, and HWM with hypothesis-written memory on the same utterances.
  - Primary metric: WER and repeat-mention entity accuracy stratified by controlled pronunciation variation, with paired conversation-level bootstrap confidence intervals.
  - Stop condition: Stop the experiment as unsupported if HWM does not outperform matched-content tuned text on the primary WER metric in the pronunciation-shift condition.
- **Hypothesis:** Multiple training seeds will preserve the direction of HWM’s gains but reveal whether the reported effect sizes are stable.
  - Baseline: The reported single-seed TRADE HWM and no-context floor, retrained with identical data and hyperparameters across independent seeds.
  - Primary metric: Mean WER improvement over floor and between-seed standard deviation on Fisher, AgentCalls, and TEDLIUM.
  - Stop condition: Stop the adoption claim if the sign of HWM’s improvement reverses for any primary dataset in a substantial fraction of seeds or if confidence intervals span no meaningful improvement.
- **Hypothesis:** Confidence-aware writing and entity consolidation can reduce memory contamination and eviction without sacrificing retrieval recall.
  - Baseline: Default HWM with recency-capped store and τw=1, compared with τw=2 and a confidence-aware/consolidated writer at matched store capacity.
  - Primary metric: WER, write precision/recall, retrieval recall@32, and the rate of later-repeated entities lost to eviction.
  - Stop condition: Reject the modification if it improves write precision but reduces WER or retrieval recall on the primary evaluation splits.

## Provenance

- Schema: `paper-summary-v1`
- Profile: `deep`
- Provider: `reviewed-candidate`
- Generated: `2026-12-23T15:01:40.290395+00:00`
- Document SHA-256: `266b38d701cc3098c963f8635bd3ced547a5f6b3c854331cbd6c8fd6957539be`
- Metadata SHA-256: `8426ac9adf81fc091db68a8e7b649e319c429dbdef003d92bdbcbf317a48a5db`
- Blocks: 180
- Deterministic repair attempts: 0
