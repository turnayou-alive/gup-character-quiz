# V0.14 Feature 04 — EOD 2026-12-13

## User-approved operating direction
- 「請繼續」及同義回應，未明確指定旁支時，一律沿既有 ROAD MAP 與優先級推進主軸。
- Release First: P0 correctness, P1 meaningful UX, P2 optional, P3 research. Record side ideas in backlog; do not divert work without explicit direction.
- Maintain algorithm consistency and traceable backups per development-protocol-algorithm-consistency-01.md (commit 28f4818936784c691ee788a2946cecb71e3ca1d8).

## Verified current baseline
- feature-v0140-04-integrated-preview-01.html, commit d0841d8d54980a1822163af17efeb050b08154ac, blob 0975212d2350adf7711f34d5c39464e1488c7d25.
- feature-v0140-04-integrated-preview-test-01.json, commit e34c42aca07485f0772ad00b24f94fcf6ac25f29.
- Integrated 13 question edits, late top-five candidate focus, humor calibration, Q30 max union, symmetric exposure coupling 1/3, approved Q0 wording (mean mapping provisional), Q31 comic.
- 455 synthetic sessions, seed24680, 65 targets x seven weights: top1 413, top5 450, top10 454, valid448, budget violations0, discovery1344/basic violations0, score trace mismatches0/29575. Prior failed integration had541 mismatches; source not preserved, exact failure not reproduced. Shared exposure helper resolves observed discrepancy.
- Live version unchanged. Browser/mobile/Pages and version labels not verified. Synthetic oracle is not human preference validation.

## Next work (mainline)
1. P0 necessary narrative calibration: retain fine-grained growth/softening/reflection/tradition distinctions; resolve recognition/rival semantics and distribute options without forcing similar choices. Review Q0 mapping and roster scope (Ram absent; expansion deferred unless necessary).
2. Preserve baseline and candidate source/test configuration before expected divergence; run paired regression, check rank/trace, discovery evidence and backtracking. Save failed candidates when useful, read back commits.
3. Produce RC01 standalone HTML, check labels/export, remove obsolete empty relationship UI if appropriate.
4. Full regression and actual desktop/mobile QA, user feedback, fix P0 issues.
5. Release only after approval; preserve previous live version.

## Deferred
Relationship/CP module, expanded roster, exhaustive taxonomy refinement, new selection research, historical root-cause archaeology. Missing homogeneity audit checkpoint may be reconstructed if useful for handoff, not a release blocker. No diversity penalty.

## Progress
Subjective estimate ~80%, not measured completion or calendar promise. No additional code change in this EOD checkpoint. Next session starts at necessary narrative calibration, not a new research branch.
