---
name: arch-kb
description: Capture or refresh verified cross-repo architecture knowledge (glossary, deployed infrastructure, canonical nodes, typed data/runtime edges, ordered lineage flows, code anchors, and domain concepts) in a Git-controlled architecture knowledge base. Optional explicit-invocation skill; run /arch-kb capture <topic> or /arch-kb refresh <topic>.
disable-model-invocation: true
---

# Architecture & Concept Knowledge Base Skill

Use this optional skill to maintain a Git-controlled architecture knowledge base
(`<arch-kb-repo>/graph/`) and repo-local domain concept docs (`docs/concept/`),
optionally served read-only by a local stdio MCP server (`arch-kb`).

This skill does **not** replace native source inspection, `architecture-review`
preflight, or the two fresh final reviewers. Keep default project workflows usable
without installing any KB server or global hook. For full setup instructions, see
`docs/ARCH_KB_SETUP.md` in the template repository.

## Commands

Invoke explicitly with `/arch-kb ...` (Copilot CLI) or `$arch-kb ...` (Codex):

- **`/arch-kb capture <topic>`** *(Codex: `$arch-kb capture <topic>`)* — Distill
  verified findings from the current session or feature into `<arch-kb-repo>/graph/`
  YAML files, optional curated architecture docs, and/or repo-local concept docs
  (`docs/concept/<concept-slug>.md`, using a portable kebab-case filename slug).
- **`/arch-kb refresh <topic>`** *(Codex: `$arch-kb refresh <topic>`)* — Reconcile
  an existing KB topic, flow, or concept against live repository checkouts,
  updating moved paths, symbol declaration IDs, `confidence`, and `last_reviewed`.

## Mandatory Rules

1. **Update in place — never duplicate:** Resolve `<arch-kb-repo>` and confirm
   destination privacy/authorization first, then inspect existing entries via the
   single lookup procedure in **Resolving `<arch-kb-repo>`** below (adoption-verified
   MCP server with matching live `get_kb_info()` root, or fail-closed validated
   YAML snapshot). Update existing entries cleanly instead of creating parallel
   records.
2. **Canonical scoped IDs:** Prefix every ID by role/scope so distinct
   environments, vhosts, replicas, or schemas never collide:
   - Applications & libraries: `app:*`, `svc:*`, `lib:*`, `pkg:*`, `tool:*`
   - Messaging & queues: `broker:<env>:<vhost>:*` (or `queue:*` / `topic:*`)
   - Data stores & tables: `db:<system>:<role>[:schema.Table]` (separate `primary`
     vs. `readonly` replicas)
   - Infrastructure & externals: `infra:*`, `ext:*`, `hw:*`
   - Auth & config seams: `secret-ref:*`, `config:*`
   - End-to-end lineage flows: `flow:*`
   - Domain concepts (repo-local or bridged): canonical ID `concept:<concept-slug>`
     with portable kebab-case doc filename `docs/concept/<concept-slug>.md`
     (never put `:` in filenames)
3. **Separate edge categories:** Tag every edge with either:
   - `category: data` (`publishes`, `routes`, `consumes`, `reads_table`,
     `writes_table`, `derives_column`, `replicates_to`, `reads_blob`,
     `writes_blob`, `calls_api`), OR
   - `category: runtime` (`depends_on`, `loads_plugin`, `authenticates_with`,
     `requires_credential`, `configured_by`, `hosts`, `replays_dlq`).
4. **Use canonical application/service names:** Prefer canonical app/service node
   IDs over generic hosting labels in flows and diagrams, and keep host processes
   distinct from dynamically loaded plugins or packages.
5. **No line numbers in code anchors:** Store
   `{ repo, path, id_scheme: "decl" | "module" | "path", symbol, confidence: "declared" | "static" | "observed" }`.
   Set `confidence: static` only after verifying that the file and symbol exist in
   the live local checkout; otherwise keep `declared`.
6. **Strict secrets & destination privacy hygiene:** Never store passwords, API
   keys, tokens, hashes, certificates, private endpoints, or connection strings;
   model credentials only as opaque `secret-ref:*` IDs and config key names.
   Before reading or writing internal topology, system names, or proprietary
   business rules in `<arch-kb-repo>` or a repo-local `docs/concept/` file,
   confirm the destination repository is authorized and appropriately classified
   (never write private company topology into a public repository). If accidental exposure
   occurs locally, stop publication immediately: remove the content from the
   working tree, unstage it from the Git index, drop or amend any unpushed local
   commits carrying it, and verify `git status`, `git diff --cached`, and outgoing
   commit history are clean before any push. If already pushed, stop and follow
   explicit history-withdrawal/privacy procedures.
7. **Keep doc links valid:** Every path in a `docs:` list inside `<arch-kb-repo>`
   must exist inside `<arch-kb-repo>`.
8. **Federated scaling & concept boundaries:** Map only cross-repo seams in the
   central `<arch-kb-repo>/graph/`. Keep repo-internal classes, high-volume table
   catalogs, and business metric/domain rules local to their owning repository
   (`docs/concept/<concept-slug>.md` and optional auto-synced repo-local maps)
   linked via a thin central bridge referencing canonical node IDs.

## Resolving `<arch-kb-repo>` (Before Reading or Writing)

1. Confirm authorization for the active agent session before probing any
   configured MCP server or reading private paths. Only if the session is
   authorized for that adoption-verified, appropriately scoped `arch-kb` MCP
   server, run one root-only handshake (`get_kb_info()`, returning only
   `{ repo_root }` with no graph data) and reuse that result below; otherwise skip
   the MCP probe completely.
2. Resolve the target KB checkout in this order:
   - Explicit path supplied with the command (for example, `/arch-kb capture <topic> --repo <path>`).
   - Configured default: `ARCH_KB_REPO_ROOT` environment variable and/or the
     active opt-in routing block's configured `<arch-kb-repo>` path (if both are
     set and disagree, **stop and ask the user** before any graph lookup or write).
   - If neither an explicit path nor a configured default is set, the canonical
     `repo_root` already returned by the single authorized `get_kb_info()`
     handshake above.
   - A `graph/` directory inside the current repository (when invoked inside the KB repo itself).
3. If `<arch-kb-repo>` still cannot be resolved unambiguously, **ask the user for
   the checkout path before reading or writing any KB files.**

### Shared Fail-Closed Lookup Procedure

1. Confirm authorization and privacy classification for `<arch-kb-repo>`, the
   active agent session, and every output/concept repository destination
   **before** any private graph lookup, read, or write.
2. Confirm a pre-approved, trusted fail-closed validator command exists for the
   selected `<arch-kb-repo>` before executing any validator script or making edits
   (authorization to read a `--repo` checkout does not authorize running
   unreviewed scripts from it).
3. Reuse the single authorized `get_kb_info()` root-check result from step 1
   above (when the MCP server was probed):
   - If that server reported a live `repo_root` matching `<arch-kb-repo>`, use MCP
     lookup tools (the server validates the full snapshot fail-closed on every
     load/reload). If the MCP server returns a validation error, **stop
     immediately** — do not fall back to unvalidated YAML or continue normal
     capture/refresh.
   - Otherwise (YAML-only, unverified or unprobed server, `get_kb_info()` absent,
     or `repo_root` mismatch after `--repo <path>`), bypass MCP, run the approved
     fail-closed validator (emitting the verified file inventory and SHA-256
     digests, or an immutable validated snapshot), and read only bytes matching
     those verified digests (discarding and re-validating if any file changes). If
     validation fails or no approved validator is configured, **stop immediately**
     and report the error.
4. Before applying edits in `capture` or `refresh`:
   - **Central KB (`<arch-kb-repo>/graph/`):** verify canonical-path containment
     inside `<arch-kb-repo>` (rejecting symlinks or Windows junctions escaping
     the root, including through parent directories), capture one fresh
     digest-bound local snapshot from the approved fail-closed validator, and
     **always derive the final graph edit plan directly from that fresh
     snapshot** (rather than from earlier MCP or initial YAML reads).
   - **Every non-graph write target (curated KB docs under `<arch-kb-repo>/docs/`,
     repo-local `<repo>/docs/concept/<slug>.md`, or data maps):** verify
     canonical-path containment inside its authorized repository root (rejecting
     escaping symlinks or junctions, including parent directories), record each
     destination file's current SHA-256 digest (or expected absence for new
     files), and derive the edit plan from that state.
   - **Atomic pre-write check (before the first write):** recheck the **entire**
     validated graph file inventory and all of its digests (plus expected absence
     for any new flow files) **and** every non-graph destination's digest/absence
     and containment immediately before writing (holding a local write lock/guard
     where concurrent editors exist). If any file in the graph inventory or any
     non-graph target changed, unexpectedly appeared, or fails containment, abort
     and replan **without writing any files**. Normal `capture` and `refresh`
     require a valid pre-read snapshot; repairing a broken KB requires a separate
     explicit user repair request.

## Proactive Capture Suggestions (Opt-In Routing Block Only — Never Auto-Write)

This bundled skill enforces explicit-only invocation (`disable-model-invocation: true`
for Copilot CLI and `agents/openai.yaml` `policy.allow_implicit_invocation: false`
for Codex) so it never activates automatically in fresh checkouts that have not
opted into an architecture KB. Proactive capture reminders live in the separately
installed opt-in routing block documented in `docs/ARCH_KB_SETUP.md` (Step 3).
When that opt-in routing block is installed and active for a configured KB, and
the agent notices:
- an unmapped acronym/component/seam, a new or changed cross-repo/data source flow,
  or a drifted KB entry; OR
- a domain concept or business rule the user defines or refines (definition, grain,
  status rules, non-additive caveats, or implementation boundary),

it appends a concise **Suggested KB Capture** note (2–4 lines) naming the exact
command (`/arch-kb capture <topic>` / `$arch-kb capture <topic>`, or `refresh`),
the target `docs/concept/<concept-slug>.md` doc if applicable, and the 1–3
concrete items worth capturing. Wait for explicit user confirmation before
editing KB or concept files.

## Capture Workflow (`capture <topic>`)

1. Resolve `<arch-kb-repo>` and inspect its existing KB state using the **Shared
   Fail-Closed Lookup Procedure** above (`get_landscape`, `resolve_term`,
   `trace_flow` via matched compliant MCP, or validated YAML snapshot). Stop if
   pre-read validation fails.
2. Verify component boundaries, config keys, and code anchors against live local
   repository checkouts.
3. Update the minimal set of files:
   - `<arch-kb-repo>/graph/glossary.yaml` — new team acronyms/aliases only.
   - `<arch-kb-repo>/graph/infrastructure.yaml` — only when deployed infra or
     hard platform constraints change.
   - `<arch-kb-repo>/graph/nodes.yaml` — canonical nodes, verified code anchors,
     and `last_reviewed` (ISO date).
   - `<arch-kb-repo>/graph/edges.yaml` — typed `data` / `runtime` edges with
     concise `notes` and `docs`.
   - `<arch-kb-repo>/graph/flows/<flow-name>.yaml` — ordered end-to-end steps for
     multi-component data or request flows (update `<arch-kb-repo>/graph/manifest.yaml`
     whenever flows are added, renamed, or removed).
   - Repo-local artifacts when applicable: regenerate any auto-synced domain data
     map (for pipeline/schema changes) and/or create or update
     `<repo>/docs/concept/<concept-slug>.md` (canonical ID `concept:<concept-slug>`)
     for business concepts and metrics.
4. Run the KB repository's fail-closed validator directly against the **selected
   `<arch-kb-repo>/graph/` checkout** (confirming its effective root equals
   `<arch-kb-repo>`, failing on missing/unreadable required graph files
   `manifest.yaml`, `glossary.yaml`, `infrastructure.yaml`, `nodes.yaml`,
   `edges.yaml`, or an unreadable/missing `graph/flows/` directory whenever
   `manifest.yaml` declares non-empty `flows`, `manifest.yaml` expected-flows
   inventory mismatches, schema violations, duplicate node/infra/flow IDs,
   unresolved `infrastructure.node_id`, `edges`, `glossary`, or `flows`
   (`steps[].node` / `tables[]`) references, missing `docs:` paths inside
   `<arch-kb-repo>`, and secret patterns); any MCP test suite supplements this
   check rather than replacing live-graph validation. If validation fails or no
   validator is configured, report the exact failure and affected files, preserve
   any unrelated local edits, and do **not** claim capture succeeded or commit
   invalid state.
5. For **every affected repository** (`<arch-kb-repo>` and any owning repo where a
   concept doc or data map changed), report `git status --short` (explicitly
   listing newly created untracked files without staging them) alongside
   `git diff --stat` for modified tracked files, plus any unverified assumptions,
   so the user can review every created and edited file before committing.

## Refresh Workflow (`refresh <topic>`)

1. Resolve `<arch-kb-repo>` and inspect the target topic using the **Shared
   Fail-Closed Lookup Procedure** above (`resolve_term`,
   `impact_analysis(..., category="runtime", direction="both", depth=3)`,
   `trace_flow` via matched compliant MCP, or validated YAML snapshot following
   `category: runtime` edges bidirectionally up to 3 hops so shared-credential and
   shared-config dependents are never missed). Stop if pre-read validation fails.
2. Check every anchored `{ repo, path, symbol }` against its local checkout.
3. Report missing or ambiguous symbols explicitly — never silently rebind an
   ambiguous match, and downgrade any unverified/missing anchor from
   `confidence: static` back to `confidence: declared` (with a clear review note)
   rather than leaving a stale `static` claim.
4. Update verified paths/symbols, set `confidence: static` and `last_reviewed` to
   today's date only for confirmed matches, run the KB fail-closed validator
   directly against the selected `<arch-kb-repo>/graph/` checkout (failing closed
   on errors without claiming success), and report `git status --short` plus
   `git diff --stat` per affected repository for review before committing.
