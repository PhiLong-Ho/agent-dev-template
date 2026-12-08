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

## Requirements

### Functional Requirements

Baseline FR-009/WF-TOOLS-001 owns default-tool behavior. FR-007/WF-REFERENCE-001
continues to own the independent [UI-reference protocol](../ui-reference/README.md).
FR-004/005/006/008 and their WF records are retired history, not future work.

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
