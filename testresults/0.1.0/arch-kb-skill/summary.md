# Optional Architecture & Concept KB Skill (`arch-kb`) Verification

Owner request: generalize the optional architecture knowledge base skill (`arch-kb`),
author setup instructions covering both YAML-only and optional local read-only MCP
adoption, and add them to `agent-dev-template` without altering native defaults.
Contracts: FR-009 / `WF-TOOLS-001` (unchanged native defaults) and FR-010 /
`WF-ARCHKB-001` (manual opt-in skill and setup contract).

Windows host on Python 3.13, base `7247e06fe5dd3c2e34e19a96d8031934371f8c31`,
dirty feature branch `feat/arch-kb-skill`.
Tested source inventory SHA-256:
`b912a24c118ccb4dc3307d4d88b2bf0d601123efdb4f37ccee21a966825532d5`.
Host report (`host-results.json`) SHA-256:
`31638e9843c8b586c15ac0e44e87fe4f59642c980c75e67b9b5638f642214cc6`.
Later evidence-descriptor and summary updates under `testresults/0.1.0/arch-kb-skill/`
and `docs/changes/arch-kb-skill.md` are checked separately by documentation,
privacy, and coverage validators and do not claim a new test run.

- `python tools/quality.py`: passed; **97 passed, 1 skipped** (`tests`: 97.09 s;
  `lint`: 0.32 s; `format`: 0.37 s; `ui-references`: 0.21 s). The skipped symlink
  privacy case requires an unavailable Windows privilege; Linux symlink behavior
  remains unverified here.
- Requirements, privacy, coverage, and documentation gates all passed (`exit 0`).
- All 6 starter YAML blocks in `docs/ARCH_KB_SETUP.md` (`manifest.yaml`,
  `glossary.yaml`, `infrastructure.yaml`, `nodes.yaml`, `edges.yaml`,
  `flows/order-ingestion.yaml`) parsed cleanly with zero dangling references and
  verified bidirectional runtime traversal.
- All 3 Mermaid diagrams in `docs/architecture/features/default-tooling.md`
  rendered cleanly with `mmdc.cmd`.
- Zero proprietary terms or credentials found in tracked additions.
- Remaining manual gaps (`WF-ARCHKB-001`): live Copilot CLI and Codex explicit-only
  invocation, root-override handling, snapshot validation, scoped private MCP
  execution, and rollback rehearsal require verification upon adoption.

Raw host outcomes and source bindings are preserved in the
[verified archive descriptor](archive.json). The local archive at
`artifacts/evidence/arch-kb-skill-v6/evidence.zip` passed
`python tools/evidence.py verify` (17 files, 190,429 raw bytes, 38,069 archive
bytes, SHA-256 `4456057a9d6baa6d5bd309b7ba3999618e790c90d628f039833c7959891e7c69`).
The ZIP stays local-only and is not committed or uploaded.
