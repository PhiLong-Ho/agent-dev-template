# Feature Specification: Agent development workflow template

**Created**: 2026-10-17
**Status**: Initial reusable contract; execution evidence is recorded separately.
**Input**: Reuse the spec-driven development and release workflow in future projects.

## User Scenarios & Testing

### User Story 1 — Start a project (Priority: P1)

Generate a repository, configure project commands and follow a concise onboarding
route without carrying Android code, credentials or historical approvals.

**Independent Test**: Initialize a temporary copy, run host checks and inspect the
changed configuration. Apply protection to an authorized GitHub repository.

**Acceptance Scenarios**:

1. **Given** a fresh checkout, **When** host checks run, **Then** real reference
   tests, formatting, lint, document links and requirement freshness are checked.
2. **Given** a generated project, **When** initialized, **Then** its name/repository
   change and inherited approvals are removed; new contents need fresh reviews.
3. **Given** an authorized repository, **When** protection is applied, **Then** PRs,
   an up-to-date `host` check, resolved conversations and administrator enforcement
   are required, and force pushes/deletions remain disabled.

### User Story 2 — Develop with traceable decisions (Priority: P1)

Write a spec, resolve consequential design decisions, implement and verify the
result before independent review. Preserve concise, inspectable evidence.

**Independent Test**: Introduce unmapped/stale tests, alter an approved candidate,
and corrupt archived evidence; gates must reject each case.

**Acceptance Scenarios**:

1. **Given** a UI change, **When** a material decision remains after expert review,
   **Then** present the proposal and ask the user before dependent implementation.
2. **Given** an exact authorized correction, **When** no material ambiguity emerges,
   **Then** a brief expert proposal permits implementation without repeated approval.
3. **Given** changed tests, **When** coverage has not been reconciled/refreshed,
   **Then** validation fails; mapping never implies execution or visual approval.
4. **Given** fewer than two fresh approvals or changed candidate contents,
   **When** push/release checks run, **Then** publication is blocked.

### User Story 3 — Publish inspectable releases (Priority: P1)

Build a configured artifact and publish it with current test results, coverage,
changelog notes and durable raw evidence, only after passing release gates.

**Independent Test**: Build a local release fixture, inspect reports and alter
source/result/artifact hashes; publication must refuse before remote mutations.

**Acceptance Scenarios**:

1. **Given** a matching version tag/changelog and passing current checks, **When**
   packaging runs, **Then** Markdown/JSON reports, artifacts, raw ZIP, descriptor
   and checksums bind to the same source and workflow run.
2. **Given** failed/skipped/unrun checks, **When** reporting runs, **Then** actual
   counts and gaps remain explicit; failed/missing results block publication.
3. **Given** corrupt/missing/mismatched evidence or an existing published release,
   **When** publish runs, **Then** no release is overwritten or made public.

### User Story 4 - Use default source tools and current UI references (Priority: P1)

Use native file reads, scoped searches and ordinary shell/test commands directly.
Project setup and agent work require no graph service, hook, skill or installation.

**Independent Test**: Run the normal host and release fixtures without graph
packages installed; verify the independent UI-reference gate still rejects changed
sources/images and missing approval/state information.

**Acceptance Scenarios**:

1. Given a fresh checkout, when installing the documented development dependencies
   and running host checks, then no graph CLI, daemon, hook or index is required.
2. Given a normal release, then report, artifact, source, checksum, archive and
   privacy checks remain mandatory without graph generation or graph assets.
3. Given obsolete release graph configuration, then validation rejects it with
   migration guidance rather than silently changing its intended release contents.
4. Given a UI change, then latest approved references remain bound to current
   source/images and actual approval independently of code-navigation tools.

Graph routing, its installer, release snapshots and usage observation were retired
at the owner's request. Their stable requirement IDs remain historical records,
not pending work. The obsolete installation guide and graph-specific search
configuration are omitted from current checkouts. Retained caches and historical
evidence remain private.

### Edge Cases

- Templates copy files, not account authorization, secrets or repository settings.
- CI validates attestations; it cannot authenticate reviewer independence or run
  AI reviewers without a configured agent session/provider. Never fabricate them.
- Unavailable agent/device/service checks remain unverified. Missing permissions
  or plan support can prevent GitHub branch protection; report the actual error.
- Local archives remain local until an authorized upload; target URLs are pending.

## Requirements

### Functional Requirements

- **FR-001**: A small working CLI example MUST greet a trimmed nonempty name,
  preserve Unicode and reject blank input. It demonstrates acceptance testing;
  it is replaceable project code.
- **FR-002**: Initialization MUST validate project/repository identifiers, update
  project configuration and invalidate inherited approval records without deleting
  user source or changing repository history/settings implicitly. CI MUST reject
  a configured repository identity that differs from its actual repository.
- **FR-003**: GitHub setup MUST apply the configured strict PR/host protection
  within the authorized repository and expose failures rather than claim success.
  Existing protection MUST be preserved for explicit reconciliation, not overwritten.

- **FR-004**: Retired: automatic graph routing and mandatory graph navigation are removed. Use ordinary source tools directly; retain this ID for historical traceability.

- **FR-005**: Retired: the user-scope graph installer and installed graph skills/hooks are removed. Unrelated user settings and native tool permissions are outside this retired feature.

- **FR-006**: Retired: releases no longer construct or require Graphify snapshots. Existing historical release evidence remains immutable; current release integrity checks remain mandatory.

- **FR-007**: A master UI reference catalog MUST identify latest approved renders
  per screen/state/configuration, source fingerprints, raw evidence location and
  actual reviewer identity/date. Validation MUST reject missing/altered references
  or changed relevant UI sources. Updates require inspection and actual approval;
  preserve history in evidence archives. No-UI projects explicitly declare scope.

- **FR-008**: Retired: graph usage observation and statistics commands are removed.
  Existing private graph caches, telemetry and backups remain excluded from source
  and publication; historical measurements are not current execution evidence.

- **FR-009**: Default tooling MUST use direct source inspection, scoped native
  searches and ordinary project commands without graph routing or dependencies.
  Host/release commands MUST run with development dependencies alone. Reject the
  obsolete release.knowledge_graph option; preserve release integrity/privacy and
  the independent latest-approved UI-reference gate. (WF-TOOLS-001)

- **FR-010**: The template MAY ship an optional, explicit-invocation architecture
  and domain-concept knowledge base skill (`.agents/skills/arch-kb/`) and
  standalone setup guide (`docs/ARCH_KB_SETUP.md`) without altering default native
  tooling, `requirements-dev.txt`, or host/release gates. The skill and guide MUST
  define both YAML-only and optional read-only MCP adoption paths, require matching
  MCP root or YAML fallback, specify fail-closed graph validation and destination
  privacy/secrets checks on adoption, and require explicit user confirmation before
  writing any KB or concept files from proactive suggestions. (WF-ARCHKB-001)

### Nonfunctional Requirements

- **NFR-001**: Spec and observable acceptance precede implementation. UI expert
  proposals precede dependent UI work; material ambiguity waits for user decisions.
  Shared design/state, accessibility, recovery and performance constraints apply
  across relevant surfaces. Rendered acceptance and performance remain separate.
- **NFR-002**: Stable requirement IDs, concrete checks, dimensions and gaps MUST
  stay reconciled. Every test edit/addition/removal refreshes generated inventory
  and canonical source fingerprints; stale or unmapped checks fail validation.
- **NFR-003**: Exactly two fresh independent reviewers MUST approve the completed
  candidate digest before each push/release, including initial template publication.
  Any content change except the approval record invalidates both. Protected main
  requires a PR after the first reviewed creation of an empty repository.
- **NFR-004**: Raw runs MUST preserve bytes in ignored versioned folders and verified
  archives. Git stores concise summaries/descriptors/reports. Reject corrupt,
  missing/unexpected/unsafe members, Windows sanitization aliases/device names,
  source mutations and overwrites. Preserve failures and originals; disclose scope,
  local-only/pending/expired availability and configured retention.
- **NFR-005**: Host execution MUST validate configured argument-array commands,
  preserve raw logs and structured outcomes/source provenance, and return failure
  for nonzero commands or invalid/missing test outcomes. No shell interpolation.
- **NFR-006**: Release MUST require current successful host checks and validated
  test counts, tag/version/changelog agreement, source/coverage/report/artifact/
  archive bindings and checksums before remote calls. Attach Markdown/JSON reports
  and raw evidence, link changelog/release/workflow, and refuse published overwrite.
  CI transfer MUST preserve the exact validated publication file set regardless
  of artifact extension or dot-prefixed filename, excluding intermediate/raw directories.
- **NFR-007**: README stays concise; maintain onboarding, design, architecture and
  owning feature diagrams. Check links, lint/format and documentation integrity.
  Documentation paths MUST normalize filesystem aliases consistently; Windows
  short/long path forms MUST return link findings rather than crash validation.
  Mark device/E2E/visual/performance gaps; never silently bless screenshot baselines.

- **NFR-008**: Coding work MUST follow a dedicated practice guide with affected
  requirements, conservative test selection, targeted iteration, complete required
  candidate checks and a freeze covering source/tests/docs/coverage/evidence before
  two fresh independent reviews. Reuse only valid source/configuration-bound
  evidence, without implying new execution or retaining approvals after content
  changes. Record available durations and rerun reasons; identify pending automation
  and keep reusable practice aligned with adopting projects. (WF-PRACTICE-001)

- **NFR-009**: Configured local commands MUST stream byte-preserving stdout/stderr,
  bounded structured events and current status to an independent read-only viewer.
  Distinguish heartbeat/output/progress, quiet warnings, deadlines and final results.
  Enforce configurable finite deadlines, bounded owned-process cleanup, and failure
  on capture errors/output limits. Observation MUST NOT start, cancel or retry work;
  stale/missing state remains unknown. Preserve partial failure evidence, represent
  unknown totals honestly, and require no cloud service/model calls/raw prompts.
  Final monitoring faults, including after the last command, MUST prevent a passing
  host/build result and exit code while retaining the child's actual exit code.
  Monitoring MUST preserve previously valid configured command names.
  (WF-MONITOR-001)

- **NFR-010**: Maintain a source-linked system/component overview and an indexed
  overview and sequence diagram for each feature owner. Record architectural
  impact for every task. Changes that may affect ownership, interfaces, processes,
  concurrency, persistence, lifecycle or shared/delivery contracts require a fresh
  architecture expert's approach review before dependent implementation. Resolve
  material uncertainty with the user and revisit material departures. Reconcile
  source and rendered diagrams; architecture review is separate from UI preflight
  and both final approvals. Documentation is not runtime verification. Every new version candidate, including
  patch, prerelease and documentation-only
  releases, MUST receive a fresh architecture expert's explicit approval after
  checks/evidence and before two final reviewers and release authorization steps.
  Task-level N/A MUST NOT waive release review. Record cumulative release scope,
  exact pre-attestation snapshot, actual reviewer/verdict, findings and gaps; block
  tag creation/push, release dispatch, signing and publication without approval.
  The verdict record is included in the final canonical candidate; do not add a
  digest exclusion. Changed inputs require renewed architecture review. (WF-ARCH-001)

- **NFR-011**: Personal application screenshots, device dumps/logs and account
  content MUST remain private local evidence and MUST NOT enter Git or public
  artifacts. Public host uploads MUST include only their current run and pass an
  indexed-path and actual-input privacy guard; rejected inputs MUST block upload.
  Public release packaging MUST inspect uncompressed current-host input before
  sealing. Publication MUST reject forbidden archive member paths or capture/archive
  signatures even when their member, archive and package hashes are valid.
  Intentional public UI references MUST use reviewed synthetic fixtures. Privacy
  withdrawal MUST be explicit and never count as verified evidence; retained
  historical files MUST still pass original integrity checks. Legacy graph state
  and telemetry-store paths MUST remain rejected from tracked candidates and
  public evidence after removal of active graph tooling. Recognized cache paths
  MUST be rejected in the public evidence root and its ancestors, in indexed
  paths, and in sealed archive member paths. Renamed SQLite databases MUST be
  rejected from public host evidence by signature.
  (WF-PRIVACY-001)

### Key Entities


- **Project configuration**: replaceable argument-array gates/build commands and artifacts.
- **Requirement mapping**: stable criterion, concrete checks, dimensions and explicit gaps.
- **Candidate**: canonical Git path/mode/blob digest excluding only its approval record.
- **Evidence run**: commands, outcomes, source fingerprints, configuration and raw bytes.
- **Release package**: artifacts, current report/evidence and verified checksum manifest.

## Success Criteria

### Measurable Outcomes

- **SC-001**: A fresh checkout runs the documented host command without a device.
- **SC-002**: Fault tests reject stale coverage/approvals and altered evidence/releases.
- **SC-003**: Generated repositories have an explicit adaptation/activation checklist.
- **SC-004**: Current release reports show actual counts and remaining requirement gaps.

## Assumptions

Python 3.11+ runs workflow tooling; project languages may differ. GitHub CLI handles
authorized repository setup/publication. The agent environment must support fresh
independent reviewers. No global agent configuration or graph dependency is required. Project-specific build,
signing, E2E/device and visual adapters must be configured and verified explicitly.
