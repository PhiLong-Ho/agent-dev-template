# Native source tools and independent UI references

[Code map](../README.md) | [Contract](../../specs/default-tooling.md)

## Scope and source

Agents use their native file/search/shell tools directly. There is no project graph
router, service or installer. [project.py](../../../tools/project.py) owns general
configuration and source provenance; [ui_reference.py](../../../tools/ui_reference.py)
owns catalog/source/image/approval checks with a five-second Git inventory timeout and NUL-delimited paths.
[release.py](../../../tools/release.py) owns report/artifact/archive validation;
[check_privacy.py](../../../tools/check_privacy.py) retains private-state guards.

## Component overview

```mermaid
flowchart TB
    Agent[Agent session] --> Native[Read / scoped search / shell]
    Native --> Source[Current source and tests]
    Source --> Commands[Configured quality commands]
    Commands --> Supervisor[Bounded command supervisor]
    Supervisor --> Evidence[Current outcomes and raw evidence]
    UI[Actual inspected UI renders and sources] --> Catalog[Independent UI catalog gate]
    Evidence --> Release[Source-bound reports / archive / checksums]
    Catalog --> Release
    Retained[Historical private caches and backups] --> Excluded[Ignore and publication guards]
```

## Representative sequence

```mermaid
sequenceDiagram
    participant A as Agent session
    participant S as Native source tools
    participant Q as Host checks
    participant U as UI-reference gate
    participant R as Release validator
    A->>S: Read source and search directly
    S-->>A: Current source and match results
    A->>Q: Run configured commands and acceptance
    Q-->>A: Source-bound outcomes and failures
    opt UI work applies
        A->>U: Check actual approval / source / image bindings
        alt Missing or stale references
            U-->>A: Fail with specific missing or stale state
        else Current references
            U-->>A: Integrity passes, not visual approval
        end
    end
    opt Authorized release
        A->>R: Validate source, reports, artifacts and host archive
        R->>R: Check checksums, actual outcomes and member privacy
        alt Invalid or missing binding
            R-->>A: Block publication before remote calls
        else All current checks pass
            R-->>A: Validated package for authorized delivery
        end
    end
```

## Removal and lifetime boundaries

The one-time owner-authorized migration removes only owned graph hooks, skills,
instruction blocks and tool environments after verified private backups. Unrelated
settings/model/hooks remain. An inert old hook entrypoint allows already-loaded
definitions to exit without routing; fresh configuration contains no graph hook.
Restart clients to clear retained session guidance. Existing evidence/backups/caches
are preserved privately, not recopied into tracked source or published.

Retired requirement IDs stay explicitly historical. No source, tag, report or
archive from an old release is rewritten. New releases do not accept the removed
graph configuration/report field; original releases need their original tooling.
No Android/app UI behavior is changed or visually approved by this migration.

## Optional `arch-kb` cross-repo boundary (intended opt-in contract)

The template ships only the explicit-invocation skill definition
([`arch-kb`](../../../.agents/skills/arch-kb/SKILL.md)) and
[setup guide](../../ARCH_KB_SETUP.md); it bundles **no** MCP server, KB
validator runtime, or global hook, and does not alter the default native flow
above. Diagram below documents the intended opt-in adoption boundary (not a
verified runtime in this starter repository):

```mermaid
sequenceDiagram
    participant U as User
    participant A as Agent session
    participant M as Optional arch-kb MCP
    participant K as Separate arch-kb repo (graph/)
    participant R as Project repo (docs/concept/)
    U->>A: Explicit /arch-kb or $arch-kb command (or confirms suggestion)
    A->>A: Confirm session authorization before probing any configured MCP server
    opt Session authorized for adoption-verified, appropriately scoped MCP server
        A->>M: Single root-only handshake get_kb_info() (no graph data)
        M-->>A: Reported canonical repo_root (or absent)
    end
    A->>A: Resolve target KB path, confirm KB/session/output privacy, and verify approved validator exists
    alt Unresolved path, unauthorized session/destination, or no approved validator
        A-->>U: Stop and ask user before any graph lookup, script execution, or write
    else Authorized destination and approved validator confirmed
        alt Adoption-verified scoped MCP server and live repo_root matches KB checkout
            A->>M: Read-only lookup (server validates full snapshot fail-closed)
            M-->>A: Valid bounded response or explicit validation error
        else YAML-only, server unprobed/unverified, root unconfirmed, or root mismatch
            A->>K: Bypass MCP, run approved validator with file digests, and read matching bytes only
            K-->>A: Valid digest-bound YAML snapshot or validation error
        end
        alt Pre-read validation failed
            A-->>U: Stop normal flow and report invalid KB (repair requires a separate explicit request)
        else Pre-read graph snapshot valid
            A->>R: Verify component boundaries and code anchors against live source
            A->>K: Verify containment, capture fresh graph snapshot, and derive graph edit plan
            A->>R: Verify containment, record digests/absence for all non-graph targets, and derive non-graph edit plan
            A->>A: Recheck containment, full graph inventory digests, and all non-graph target digests/absence under write guard
            alt Any graph or non-graph target drifted or escapes authorized root
                A-->>U: Abort and replan without writing any files
            else All containment and pre-write digest checks pass
                A->>K: Edit minimal YAML, flow, and manifest files (keep unverified anchors as declared)
                A->>R: Edit curated KB docs and/or repo-local docs/concept/<slug>.md (if applicable)
                alt Accidental private exposure detected after edits
                    A-->>U: Stop publication, clean worktree/index/unpushed commits (or withdraw if pushed)
                else Clean privacy check
                    A->>K: Run approved fail-closed validator against selected graph/ checkout
                    alt Validation fails
                        A-->>U: Report failure and affected files, preserve unrelated edits, do not commit
                    else Validation passes
                        A-->>U: Report git status --short and git diff --stat per repo for review
                    end
                end
            end
        end
    end
```
