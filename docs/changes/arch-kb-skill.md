# Change: Optional Architecture & Concept Knowledge Base Skill (`arch-kb`)

## Contract before implementation

- **Request:** Generalize the architecture knowledge base skill (`arch-kb`), write
  setup instructions covering the Git-controlled YAML graph, optional read-only
  local stdio MCP server, proactive capture/concept habit-builder routing, and
  domain concept alignment, and add them to `agent-dev-template`.
- **Owning specs:** [Default tooling](../specs/default-tooling.md) (FR-009 /
  `WF-TOOLS-001` — default tooling remains native; FR-010 / `WF-ARCHKB-001` —
  optional `arch-kb` skill and setup guide) and [SPEC](../../SPEC.md) (NFR-007
  documentation integrity, NFR-011 evidence privacy).
- **Affected surfaces:** Optional `.agents/skills/arch-kb/SKILL.md` and
  `.agents/skills/arch-kb/agents/openai.yaml`, `docs/ARCH_KB_SETUP.md`, `SPEC.md`,
  `docs/specs/default-tooling.md`, `docs/requirements.json`, generated
  `docs/coverage.md` and `docs/coverage-snapshot.json`, and concise cross-links in
  `README.md`, `docs/ARCHITECTURE.md`, `docs/ONBOARDING.md`, and `CHANGELOG.md`.
- **Exclusions:** No runtime Python code, `project.json` commands,
  `requirements-dev.txt`, CI workflows, or retired Graph First checks are modified.
  No global hooks or MCP servers are installed by template tooling.
- **Test plan:** Run `python tools/quality.py` (requirements, privacy, coverage,
  documentation links/Spec Kit checks, ruff lint/format, UI references, and all
  Python unittest suites) plus `python tools/review_gate.py check` after two fresh
  independent reviews.

## Architecture preflight

- **Impact:** Template Python runtime, `project.json` gates, `requirements-dev.txt`,
  CI workflows, and retired Graph First guards are unchanged (FR-009 /
  `WF-TOOLS-001` isolated). However, the opt-in `arch-kb` skill and setup guide
  define cross-repository read/write boundaries (template repo vs. separate
  `<arch-kb-repo>` vs. owning project repos) and an optional local read-only stdio
  MCP boundary, so dedicated read-only architecture expert reviews were conducted
  post-drafting (explicitly not claiming pre-implementation preflight).
- **Architecture reviews & resolutions (2026-12-24 UTC):**
  - Fresh read-only architecture experts (`arch-kb-arch-expert` through
    `arch-kb-arch-approval-v4`) inspected `.agents/skills/arch-kb/`,
    `docs/ARCH_KB_SETUP.md`, `docs/architecture/features/default-tooling.md`,
    `SPEC.md`, `docs/specs/default-tooling.md`, `docs/requirements.json`,
    `docs/coverage.md`, and `tools/check_privacy.py`.
  - Findings resolved in this candidate: aligned FR-010 / `WF-ARCHKB-001` honestly
    to opt-in skill & setup contract scope (no bundled MCP/validator runtime);
    added explicit-only invocation metadata for both Copilot CLI and Codex;
    defined a single root-only `get_kb_info()` handshake against an already-trusted
    scoped MCP server with digest-bound YAML fallback; added `graph/manifest.yaml`
    flow inventory (permitting absent `graph/flows/` only when `flows: []`),
    published-doc subtree allowlist for `read_doc`, approved-validator and
    prior-content edit preconditions, pre-lookup session/destination privacy gates
    plus index/unpushed-commit rollback steps, and rendered all three Mermaid
    diagrams in `docs/architecture/features/default-tooling.md` with `mmdc.cmd`.
- **Process disclosure (NFR-010 preflight timing):** Initial drafting treated this
  doc/skill addition as N/A for runtime architecture preflight; fresh read-only
  architecture expert reviews (`arch-kb-arch-expert` through
  `arch-kb-arch-approval-v4`) were therefore conducted post-drafting rather than
  before drafting. This timing deviation is explicitly disclosed here (never
  relabeled as pre-implementation preflight). Repository owner explicitly accepted
  this disclosure and authorized proceeding to final review and branch push on
  2026-12-24T04:01:05Z.
- **Residual verification gaps:** `WF-ARCHKB-001` remains `manual` coverage; live
  Copilot CLI/Codex explicit-only invocation, root-override handling, snapshot
  validation, scoped private MCP behavior, and rollback rehearsal require manual
  verification upon adoption.

## UI preflight

N/A — documentation and optional agent skill only; no product UI or master render
assets changed.

## Implementation and verification

- Added `.agents/skills/arch-kb/SKILL.md` (generalized `/arch-kb capture` and
  `/arch-kb refresh` workflow, scoped ID conventions, `data` vs `runtime` edge
  separation, secrets hygiene, federated concept alignment, and proactive
  capture/concept suggestions without auto-writing).
- Added `docs/ARCH_KB_SETUP.md` (step-by-step setup guide for the KB repo layout,
  starter YAML schemas, optional read-only stdio MCP server, global routing block,
  domain concept template, and validation/privacy checklist).
- Linked the optional guide cleanly from `README.md`, `docs/ARCHITECTURE.md`,
  `docs/ONBOARDING.md`, and `CHANGELOG.md`.
- Verified zero proprietary references and ran full host quality checks (`python tools/quality.py`).

## Evidence and delivery

- [Current host verification summary](../../testresults/0.1.0/arch-kb-skill/summary.md)
  and [verified archive descriptor](../../testresults/0.1.0/arch-kb-skill/archive.json)
  (local-only archive at `artifacts/evidence/arch-kb-skill-v6/evidence.zip`,
  SHA-256 `4456057a9d6baa6d5bd309b7ba3999618e790c90d628f039833c7959891e7c69`,
  verified via `python tools/evidence.py verify`; raw runs stay ignored under
  `testresults/0.1.0/runs/` and are never committed or uploaded).
- Coverage report (`docs/coverage.md`) and snapshot (`docs/coverage-snapshot.json`)
  refreshed with `python tools/coverage.py update` for `WF-ARCHKB-001`.
- **Review & delivery status (pre-review frozen candidate):** Pending two fresh
  independent reviews of the staged candidate digest. After both reviewers
  explicitly approve this exact digest, record and stage their actual identities,
  timestamps, scope, and verdicts in `reviews/approvals.json`, run
  `python tools/review_gate.py check`, commit on `feat/arch-kb-skill`, and push
  the branch for PR / CI checks (owner authorized push on 2026-12-24T04:01:05Z).
