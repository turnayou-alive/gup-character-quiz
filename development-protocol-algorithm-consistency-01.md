# Algorithm consistency and traceability protocol

User-approved requirement, 2026-12-13. Applies to subsequent feature integration.

- Maintain ranking, question selection, score trace, explanations, discovery and QA export together wherever they depend on changed algorithm semantics. Prefer shared pure helpers; intentional differences must be documented.
- Before an algorithm change expected to produce divergent outputs, preserve a verified baseline (commit, file, data version, seeds and test configuration). Never overwrite the live version.
- Save the candidate source and reproducible test configuration under distinct paths, including failed candidates when useful for diagnosis; label failures clearly and do not promote them.
- After testing, commit candidate and test results with baseline reference, intended differences, observed differences, invariant checks, known limitations and acceptance decision. Read back to verify. Keep rollback reference.
- Check score/trace numerical consistency, question budget, result eligibility, discovery and backtracking as applicable. Distinguish offline simulation from browser and human QA.
- Unexpected divergence is a P0 investigation when it affects correctness; do not relax acceptance criteria merely to pass.
- Preserve release-first scope; no unnecessary historical investigation or unrelated redesign.

Reference incident: integrated-preview-01, commit d0841d8d54980a1822163af17efeb050b08154ac; regression record e34c42aca07485f0772ad00b24f94fcf6ac25f29. Failed intermediate source was not retained; this protocol addresses that gap.
