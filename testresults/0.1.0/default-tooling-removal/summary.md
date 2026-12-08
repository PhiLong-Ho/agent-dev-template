# Initial default tooling removal verification

Current post-fix outcomes are in the [privacy follow-up](../default-tooling-privacy-followup/summary.md). This initial archive predates the cache-guard correction; it remains valid only for its recorded scope.

Owner request: remove the existing graph setup and restore native development tools.
Contract: FR-009/WF-TOOLS-001; independent UI references remain FR-007/WF-REFERENCE-001.

Windows host on Python 3.13, base `f81bded460340f464cc8d00fbb8c77fcf11f2a05`, dirty feature branch.
Tested source inventory SHA-256: `98247e811cd02243bb8a9584d3dc6455b39b71e3844ef74b7725e6dc01de32b8`. The retained source.json records
the exact pre-summary file inventory; later evidence/docs-only additions are checked
separately and do not claim a new test execution.

- `python tools/quality.py`: passed; **93 passed, 1 skipped**. The skipped symlink
  privacy case requires an unavailable Windows privilege; Linux symlink behavior
  remains unverified here. The nested deliberate failing fixture tests the runner
  and is not a failed outer case.
- Lint, formatter, UI-reference, requirement, coverage, documentation and privacy
  gates passed. Test command 26.618 s; lint 0.145 s, format 0.137 s, UI 0.136 s.
  These are runner durations, not model or overall task time.
- Three synthetic migration checks passed. All 13 original configuration/runtime/
  skill files matched the protected private backup; current settings match only
  owned removal transformations. Model/environment/unrelated hooks preserved.
  Reapplying removal found zero settings/skills changes and preserved rollback bytes.
- Managed graph CLIs removed; tool inventory contains only unrelated Specify CLI.
  No matching graph worker process remained. The disconnected legacy grep script
  was retired privately. An inert cached-hook entrypoint remains until old clients
  stop using loaded definitions; it emits an empty result and does no graph work.
- Seven current Mermaid diagrams rendered and visually inspected for readable
  labels, arrows and scope. This is documentation review, not product UI acceptance.
- DexDroid's documentation and privacy guards passed. No Android behavior changes,
  device/visual/product-performance checks, hosted CI, commit, push or release.

Raw outcomes, source bindings, diagram renders, aggregate preservation and CLI
inventory are in the [verified archive descriptor](archive.json). The ZIP and all
private configuration/telemetry/caches stay local. Raw logs contain machine paths
and are not approved for public upload. Local bytes were reopened and every member
hash verified. Reviewers can resolve the relative archive path from the repo root.
The owner's privacy review is required before any GitHub publication.
