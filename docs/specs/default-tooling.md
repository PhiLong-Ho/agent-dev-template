# Feature Specification: Default development tooling

**Status**: Owner-authorized removal; current verification recorded separately.
**Input**: Remove existing graph setup and restore default tooling.

## User Scenarios & Testing

### Direct development and review

Use Read/Grep/Glob, scoped shell searches and normal test commands directly.
No graph service, setup step, automatic guidance or search redirection is required.
A checkout contains neither the retired Graph First setup guide nor its search
configuration. Historical requirements and evidence remain traceable.
Fresh sessions use normal tools; already-open clients may retain earlier loaded
instructions until restarted. Preserve unrelated user hooks/settings and model choice.

### Normal setup and releases

Install requirements-dev.txt and run tools/quality.py. Releases contain normal
artifacts, Markdown/JSON reports, source-bound host evidence and checksums without
graph generation. The obsolete release.knowledge_graph option fails validation.
UI-reference checks remain mandatory when applicable, with the starter's honest
no-ui catalog and no invented product render/approval.

### Optional architecture & concept knowledge base (`arch-kb`)

Teams managing multi-repo systems MAY opt into the [`arch-kb` skill](../../.agents/skills/arch-kb/SKILL.md)
and [setup guide](../ARCH_KB_SETUP.md) for a Git-controlled architecture graph and
repo-local domain concept docs (`docs/concept/`). The template ships only the
explicit-invocation skill definition and setup contract (no bundled MCP server or
KB validator runtime):
- YAML-only setups work with native file reads and an adopting KB repository's own
  fail-closed graph validator without installing any MCP server or extra template
  dependency.
- Proactive capture/concept suggestions live in the separately installed opt-in
  routing block and MUST NOT modify KB or concept files without explicit user
  confirmation.
- Starter schemas and captured entries require unique canonical IDs, valid
  edge/flow endpoints, existing local doc links, opaque secret references only,
  and destination repository visibility/privacy checks before writing.

## Requirements

### Functional Requirements

Baseline FR-009/WF-TOOLS-001 owns default-tool behavior. FR-007/WF-REFERENCE-001
continues to own the independent [UI-reference protocol](../ui-reference/README.md).
FR-010/WF-ARCHKB-001 owns the opt-in `arch-kb` skill and setup contract without
changing native defaults. FR-004/005/006/008 and their WF records are retired
history, not future work.

### Key Entities

Native source tools, project commands, independent UI catalog and sealed release evidence.

## Feature flow

```mermaid
flowchart LR
    Agent[Agent request] --> Tools[Native reads / scoped search / shell]
    Tools --> Source[Actual source and tests]
    Source --> Gates[Host checks and requirement coverage]
    UI[Changed UI sources and inspected renders] --> References[Independent UI-reference gate]
    Gates --> Release[Authorized source-bound report and evidence package]
    References --> Release
```

## Success Criteria

### Measurable Outcomes

Host and release fixtures pass without graph packages; source/image changes still
invalidate UI references; source/report/archive/privacy tampering still blocks delivery.

## Assumptions

Existing private caches and old evidence remain excluded and retained. Old graph
releases need their original source/tool version for validation, not resealing by
new tooling. No remote delivery or product UI behavior changes are authorized.
