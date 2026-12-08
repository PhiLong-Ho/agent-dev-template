# Current default tooling privacy follow-up

The completed removal preserves direct source tools and independently guards old
private graph caches. NFR-011/WF-PRIVACY-001 covers force-indexed cache paths,
nested cache members and renamed SQLite public evidence. FR-009/WF-TOOLS-001 and
FR-007/WF-REFERENCE-001 remain active.

`python tools/coverage.py update` refreshed both coverage outputs after test changes.
`python tools/quality.py` passed on Windows/Python 3.13.5: **95 passed, 1 skipped**.
Lint, formatter, UI-reference, requirements, coverage, documentation and privacy
checks all passed. The sole skip needs an unavailable Windows symlink privilege.
No Linux run or authentication of human privacy judgment is claimed.

Base: `f81bded460340f464cc8d00fbb8c77fcf11f2a05` on the dirty feature branch.
Tested source inventory SHA-256: `7011a380634c426542a4ba56651c87970d1ac11e49c9792d8e29da2652bbcf49`. The retained source.json binds
exact files; subsequent record/descriptor-only additions receive scoped validation.
Runner command durations: lint 0.144 s; format 0.139 s; ui-references 0.138 s; tests 28.28 s. Full rerun reason: privacy implementation
and acceptance tests changed after a final reviewer found cache publication gaps.

Regression cases cover known private cache paths, portable separators/case,
explicitly indexed ignored caches rejected by repository/candidate guards, and
integrity-valid release archives rejected before sealing or GitHub calls. Renamed
SQLite inputs fail signature checks. Summaries and ordinary source remain allowed.
These checks do not detect all semantic private text or encoded/unknown stores.

The [archive descriptor](archive.json) points to verified local-only raw bytes;
every archive/member hash was reopened and verified. Raw logs contain machine
paths and remain private. The owner's privacy review precedes any publication.
[Initial removal evidence](../default-tooling-removal/summary.md) retains original
settings preservation, uninstall, diagram and initial host scope separately.
No app/device/performance checks, hosted CI, commit, push or release occurred.
