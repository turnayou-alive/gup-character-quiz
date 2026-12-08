# Feature04 — 2026-12-09 EOD checkpoint

## Baseline
Development HTML: feature-v0140-04-voice-recovery-01.html (8d719cc08c1f48a918f2ec581f389dbe965f3fea). Live V0.13.12 unchanged. No production HTML changes today.

## Confirmed decisions
- Core first: TOP1, 2–5, 6–10, independent discovery outside top10; relationship module deferred.
- Preserve meaningful fine-grained sets; merge only genuinely redundant semantics and distributions. Reduce player questions, not reasons to love characters.
- Humor: 愛好幽默, 俏皮, 喜劇魅力 distinct. Recognition: 認同與肯定 includes giving and receiving. Fairplay retained. Rival retirement candidate, not applied. Missing 蘭姆 roster issue.
- Narrative change: preserve temporal change; distinguish growth, softening, reflection, breaking ideological/traditional constraints (including Erika). Existing tradition/path/own definitions must be audited; no mechanical duplication.
- Funnel: broad across dimensions first, then narrow across dimensions according to emerging overlapping preference patterns. Broad evidence retained for discovery; narrow questions focus ranking. No permanent elimination.
- Q1 fixed preference among appearance/personality/narrative; Q2 starts preferred dimension. Remaining broad order should consider cognitive load, especially tied weights. Early energy permits larger option lists; later shorter options or emotionally evocative scenes. Emotional recall must also discriminate, not be filler.
- Keep 8–10 total questions including opening. Standalone HTML, no runtime AI. Preserve all characters' eligibility.
- User explicitly resumes frequent Git checkpoints; earlier pause was temporary to allow additional feedback. Save small verified commits, proactively hand off before context limit, no force push or overwriting live release.

## Saved dependencies
- feature-v0140-04-core-calibration-humor-recognition-01.json (793c976048863c47fbd2756c5cae461a597f1abe)
- feature-v0140-04-core-change-combination-01.json (cadc54487a3ecb6ba0402a9597a192be5e51c726)
- feature-v0140-04-core-change-combination-test-01.json (a709df1eaa3a4297edeefa7ee63d42d5ea51783e): A/B/C 195 each; top1 174/168/174; top5 191 each; top10 195 each; B ablation eight memberships, C wording only. Not full reallocation.
- feature-v0140-04-core-fine-grained-direction-01.json (65106afc83bceb02fdab0aa7aa9af6b979ed8516)
- feature-v0140-04-core-fine-grained-pilot-01.json (a03120ecb527587069ea2d5d2e4978f1eb9ec62a): A/D 195 each, top1 174 each, top5 191, top10 195, rank sum245, new Q32 selected4. Original response oracle lacks new facet preferences; compatibility only.
- Historical source GUP_original_history(1).md: earlier distinctions own/tradition/change, proposer vs adopter. Exact historical merge not fully recovered.

## Unsaved pacing experiment now archived
Actual baseline inline JS, 195 sessions per arm, each 65 target characters x three weights (.6,.2,.2), (.2,.6,.2), (.2,.2,.6). Seed j+12345 LCG; response .65 affinity + .35 noise, threshold .48, max floor half, 12% skip. B adds to pick utility: n>=3 ? -.035*Math.max(0,q.options.length-(n>=6?4:6)) : 0, n=answered core questions. No scoring changes.
A: top1 167, top5 189, top10 195, rankSum268, options14238, lateOptions2402, lateQuestions501, questions1671, budgetErrors0.
B: top1 161, top5 189, top10 195, rankSum278, options13725, lateOptions2026, lateQuestions498, questions1668, budgetErrors0.
Stage Q2–10 A counts [195,195,195,195,195,195,195,158,148], option sums [2990,2145,3835,1002,944,920,922,759,721].
B counts [195,195,195,195,195,195,195,156,147], sums [2990,2145,3835,952,899,878,782,634,610].
Late mean 4.79→4.07, overall options per session73.02→70.38; top1 drops 3.08 percentage points. Do not adopt blanket penalty as final.
Current broad Q25 a8, Q29 v17, Q30 p21. Tied weights sorted by ID: v→a→p, p→a→v, a→v→p. Candidate order tied remaining dimensions by descending option count: v→p→a, p→v→a, a→p→v. Preserve explicit first priority; multi-select/unsure cases need testing.
Candidate metadata breadth, cognitiveLoad, emotionalRecall, patternLinks, stageFit. Q17 candidate recall question; actual effect unmeasured. Reading length and recognition burden matter beyond option count.

## Next session
1. Compare broad ordering alone, including multi-select/unsure and paired question-keyed response randomness (previous sequential RNG confounds order effects).
2. Mark question metadata and test relevance plus candidate discrimination; avoid forcing recall or reducing useful six-option questions. Compare independent facet preference fixtures.
3. Integrate humor/recognition/change candidate data after evidence review, audit missing roster, aliases and question mappings.
4. Validate explanations/discovery, late recovery, tie boundaries, browser/mobile and real focus group. No synthetic hit rate claims as real satisfaction.
5. Preserve remaining recovery gaps and relationship deferral from previous checkpoints.
No actual browser or human fatigue validation. No formal implementation of pacing, fine-grained facets or recognition yet. Prior funnel checkpoint attempted but confirmation not available in current record; this checkpoint independently preserves its decisions.
