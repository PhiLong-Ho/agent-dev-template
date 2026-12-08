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
