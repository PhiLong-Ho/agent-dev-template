# Restore default development tooling

## Request and contract

The owner explicitly requested removal of the existing graph setup and restoration
of default tooling after token verification. The current contract is
[default tooling](../specs/default-tooling.md), FR-009/WF-TOOLS-001. Graph routing,
installation, release snapshots and usage-observation IDs are retired history;
FR-007/WF-REFERENCE-001 and release/evidence/privacy invariants remain active.

## Preflight and chosen approach

Architecture reviewer `/root/graph_removal_architecture` approved removing the
subsystem and separating raw NUL Git inventory from graph helpers. Preserve all
release source/report/checksum/archive/member-privacy validation; keep cache ignores
and private-state publication guards. The agent inspected template source and
DexDroid's three active wording references; no DexDroid product dependency exists.

Setup reviewer `/root/graph_removal_setup_review` approved the before/after route:
ordinary development dependencies and direct source/search tools replace graph
installation, hook trust, routing and query prerequisites. Preserve unrelated
configuration/model selection and UI-reference checks. Existing sessions need a
restart to clear loaded guidance. No new material preference or app UI change.

## Implementation and verification scope

Remove graph implementation/dependencies/skills and CI installation; releases omit
graph generation and reject obsolete configuration. Retain UI freshness/approval
tests in their own suite, adding filename-boundary coverage. Historical graph
contracts/notes and evidence remain explicitly inactive and source-bound.

Global removal uses exact owned handlers/marker blocks, verified protected private
backups, preserved ACLs, idempotency and an inert compatibility entrypoint. Managed
graph CLIs are uninstalled; unrelated tools/hooks/settings remain. No credentials,
personal paths, raw configurations or transcripts belong in this record.

Current host outcomes, artifact hashes and review scope are recorded after checks.
No commit, push, release, product render/device or performance approval is implied.

## Recorded checks

[Current verification and archive](../../testresults/0.1.0/default-tooling-removal/summary.md):
93 host tests passed, one Windows symlink-privilege case skipped. All configured
host gates passed. Seven diagrams rendered and inspected; three migration tests,
exact private-backup/configuration preservation and second-apply checks passed.
The late summary/descriptor-only additions receive scoped docs/privacy validation;
unchanged tooling test evidence is reused under CODING_PRACTICE. No remote delivery.

Implementation architecture follow-up: `/root/graph_removal_architecture`,
2026-10-21 08:14 UTC, explicitly approved with no blockers after inspecting source,
release validation, UI extraction, current settings and rendered diagrams. The
reviewer could not access protected original backup bytes or resolve uv in its
sandbox; original preservation/uninstall rely on the recorded author verification.
This is separate from final candidate, product UI and publication approval.


Final review identified that cache ignores alone did not enforce NFR-011 for
explicitly indexed caches or sealed archive members. The publication guard now
rejects recognized graph cache paths in both candidate and public-evidence routes,
plus renamed SQLite public evidence by signature. Regression coverage includes
force-indexed ignored caches and integrity-valid archives before sealing/GitHub.
The initial candidate approval is invalidated; a new pair reviews the changed tree.


The [post-fix full host](../../testresults/0.1.0/default-tooling-privacy-followup/summary.md)
passed 95 cases with one Windows privilege skip; all configured/static gates passed.
Its new verified local archive preserves current source/outcome bindings separately
from the initial host. `git diff --cached --check` also passes after EOF cleanup.
No publication or broader platform/product verification is claimed.

Privacy correction architecture follow-up: `/root/graph_removal_architecture`,
2026-10-21 08:21 UTC, approved with no architecture blockers. Shared guard and
validation-before-publication boundaries remain intact, diagrams remain accurate,
and arbitrary semantic text privacy remains outside this bounded guard. Host was
pending at that review; the separately recorded post-fix host subsequently passed.

## Retired setup documentation cleanup

Architecture impact is N/A. The retired guide and its local graph exclusion file
serve no active tooling. The current tooling, release and privacy diagrams still
describe the same owners and behavior.

Acceptance under FR-009/WF-TOOLS-001 removes both obsolete setup files and
reconciles their documentation links. The historical usage contract, evidence
archives and privacy guards remain in place.

Documentation links and Spec Kit sections passed using a temporary Git index
with the two deletions applied. Requirement mappings, coverage freshness and the
privacy guard passed. The full host suite did not start because WAT rejected its
runtime directory permissions.

## Delivery review corrections

Architecture expert `/root/graph_privacy_preflight` approved the approach at
2026-12-08T15:36:36.2859138Z after inspecting the staged privacy guard, evidence
and release boundaries, UI-reference inventory, and their requirements/tests.
Check both lexical and resolved evidence roots and ancestry before reading
members. Preserve the existing five-second Git inventory limit. Release sealing
and upload remain behind the same guard, and the UI catalog keeps its existing
owner and approval contract. Add focused guard and timeout tests. This was an
approach review, separate from the final approval of the delivered tree.

Leave unpublished telemetry and benchmark records in the original checkout.
Retain the previously published Graph First records and the retirement evidence.
