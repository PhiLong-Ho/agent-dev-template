# Architecture & Concept Knowledge Base Setup (`arch-kb`)

This guide explains how to set up the **optional** [`arch-kb` skill](../.agents/skills/arch-kb/SKILL.md)
for multi-repository systems that benefit from a Git-controlled, read-only
architecture and domain-concept knowledge base.

**Opt-in only:** Default `agent-dev-template` workflows use native source reads,
scoped searches, and ordinary project commands directly — no knowledge base,
local MCP server, or global agent hook is required for `tools/quality.py` or
releases. See [default tooling](specs/default-tooling.md).

---

## When to use `arch-kb`

| Scope | What it solves | Recommended lookup tier |
| --- | --- | --- |
| **Level 1 — System-wide feature** | Spans multiple repos, queues, databases, storage, and UI; prevents agents from inventing undeployed infrastructure. | `get_landscape(include_infra=true)` + `trace_flow(...)` |
| **Level 2 — Local service scope** | Touches one service plus its immediate callers and data stores. | `impact_analysis(entity, depth=1)` |
| **Level 3 — Small / single-API change** | Confirms low blast radius and resolves team acronyms to code entry points. | `resolve_term(...)` (skip KB for purely internal refactors) |
| **Auth / config / plugin / lineage seam** | Traces non-code runtime dependencies (INI/env config, shared credentials, dynamic plugins, replica lag). | `impact_analysis(entity, category="runtime", direction="both", depth=3)` |
| **Domain concept / analytics metric** | Documents business definitions, grain, non-additive caveats, and source→target table lineage. | Repo-local `docs/concept/<concept-slug>.md` (`concept:<concept-slug>`) + thin bridge |

---

## Step 1: Create the Architecture KB Repository Layout

Keep the knowledge base in a dedicated Git repository (for example,
`<workspace>/system-architecture/`) so changes are code-reviewed, diffable, and
versioned alongside your architecture docs:

```text
<arch-kb-repo>/
├── graph/                        # Human-reviewed source of truth
│   ├── manifest.yaml             # Required expected-flows inventory (flows: [...] or [])
│   ├── glossary.yaml             # Team acronyms & aliases
│   ├── infrastructure.yaml       # Actual deployed infra, hosting & constraints
│   ├── nodes.yaml                # Scoped apps, services, DBs, opaque auth/config refs, anchors
│   ├── edges.yaml                # Typed edges split by category: data vs runtime
│   ├── flows/                    # Ordered end-to-end lineage flows (*.yaml)
│   │   └── order-ingestion.yaml
│   └── data-bridge.yaml          # Optional thin bridge to repo-local data/concept maps
├── docs/                         # Curated architecture & feature design docs
│   ├── order-architecture.md
│   └── messaging-topology.md
└── local-mcp/                    # Optional read-only stdio MCP server + validator
    ├── src/
    ├── config/                   # Git-tracked templates for agent clients
    └── test/                     # Schema, referential integrity, and secret checks
```

### Minimal Starter Schemas

`graph/manifest.yaml`:

```yaml
version: 1
updated_at: "2026-01-15"
flows:
  - flows/order-ingestion.yaml
```

`graph/glossary.yaml`:

```yaml
version: 1
updated_at: "2026-01-15"
terms:
  - term: OMS
    canonical_name: Order Management Service
    node_ids: [svc:order-api]
    aliases: [Order API, OrderService]
    description: REST API accepting customer orders and publishing order events.
    docs: [docs/order-architecture.md]
```

`graph/infrastructure.yaml`:

```yaml
version: 1
updated_at: "2026-01-15"
design_guidance: >
  Use deployed RabbitMQ and PostgreSQL primary/read-replica instances.
  Do not introduce unapproved brokers or cloud storage services.
infrastructure:
  - id: infra:orders-rabbitmq
    node_id: broker:prod:/orders:cluster
    name: Production RabbitMQ (/orders vhost)
    kind: broker
    hosting: on-prem-cluster
    purpose: Durable async order and billing event delivery.
    queues: [orders.created, orders.dlq]
    constraints:
      - Separate from analytics ingestion queues; max message size 1 MB.
    docs: [docs/messaging-topology.md]
```

`graph/nodes.yaml`:

```yaml
version: 1
updated_at: "2026-01-15"
nodes:
  - id: svc:order-api
    name: Order Management Service
    kind: service
    aliases: [OMS, order-api]
    repo: order-service
    summary: Validates incoming orders, writes primary DB, publishes orders.created.
    code:
      - repo: order-service
        path: src/Orders/OrderController.cs
        id_scheme: decl
        symbol: M:Orders.OrderController.CreateAsync(Orders.CreateOrderRequest)
        confidence: declared   # promote to static only after verifying in live checkout
    docs: [docs/order-architecture.md]
    last_reviewed: "2026-01-15"

  - id: svc:billing-worker
    name: Billing Settlement Worker
    kind: service
    aliases: [billing-worker]
    repo: billing-service
    summary: Consumes orders.created events and writes settled invoice entries.
    code:
      - repo: billing-service
        path: src/Billing/OrderCreatedHandler.cs
        id_scheme: decl
        symbol: M:Billing.OrderCreatedHandler.HandleAsync(Billing.OrderCreatedEvent)
        confidence: declared   # promote to static only after verifying in live checkout
    docs: [docs/order-architecture.md]
    last_reviewed: "2026-01-15"

  - id: db:orders:primary:dbo.Orders
    name: Orders Table (Primary SQL DB)
    kind: sql_table
    aliases: [dbo.Orders]
    summary: Primary transactional order headers written by Order Management Service.
    docs: [docs/order-architecture.md]
    last_reviewed: "2026-01-15"

  - id: db:orders:primary:dbo.Invoices
    name: Invoices Table (Primary SQL DB)
    kind: sql_table
    aliases: [dbo.Invoices]
    summary: Settled invoice records written by Billing Settlement Worker.
    docs: [docs/order-architecture.md]
    last_reviewed: "2026-01-15"

  - id: broker:prod:/orders:cluster
    name: Production RabbitMQ (/orders vhost)
    kind: broker
    aliases: [orders-broker, orders.created]
    summary: On-prem RabbitMQ vhost routing OrderCreated events to billing-worker.
    docs: [docs/messaging-topology.md]
    last_reviewed: "2026-01-15"

  - id: secret-ref:orders-broker-auth
    name: Orders Broker Credential Reference
    kind: secret_ref
    summary: Opaque credential reference for /orders vhost (config key OrdersBroker:Password).
    docs: [docs/messaging-topology.md]
    last_reviewed: "2026-01-15"
```

`graph/edges.yaml`:

```yaml
version: 1
updated_at: "2026-01-15"
edges:
  - from: svc:order-api
    to: db:orders:primary:dbo.Orders
    kind: writes_table
    category: data
    confidence: static
    notes: Inserts committed order headers before outbox publish.
    docs: [docs/order-architecture.md]

  - from: svc:order-api
    to: broker:prod:/orders:cluster
    kind: publishes
    category: data
    confidence: static
    notes: Publishes OrderCreated events to orders.created queue.
    docs: [docs/messaging-topology.md]

  - from: broker:prod:/orders:cluster
    to: svc:billing-worker
    kind: consumes
    category: data
    confidence: static
    notes: Delivers OrderCreated events to billing-worker consumers.
    docs: [docs/messaging-topology.md]

  - from: svc:billing-worker
    to: db:orders:primary:dbo.Invoices
    kind: writes_table
    category: data
    confidence: static
    notes: Persists settled invoice entries idempotently per order ID.
    docs: [docs/order-architecture.md]

  - from: broker:prod:/orders:cluster
    to: secret-ref:orders-broker-auth
    kind: authenticates_with
    category: runtime
    confidence: declared
    notes: Enforces /orders vhost credentials for all publishers and consumers.
    docs: [docs/messaging-topology.md]

  - from: svc:order-api
    to: secret-ref:orders-broker-auth
    kind: requires_credential
    category: runtime
    confidence: declared
    notes: Rotating broker credentials requires coordinated reload of order-api and billing-worker.
    docs: [docs/messaging-topology.md]

  - from: svc:billing-worker
    to: secret-ref:orders-broker-auth
    kind: requires_credential
    category: runtime
    confidence: declared
    notes: Shares the /orders vhost credential with order-api; reload together on rotation.
    docs: [docs/messaging-topology.md]
```

`graph/flows/order-ingestion.yaml`:

```yaml
version: 1
id: flow:order-ingestion
name: Order Creation to Billing Settlement
summary: End-to-end lineage from API intake through primary DB and message queue to billing.
triggers: [POST /api/orders]
tables: [db:orders:primary:dbo.Orders, db:orders:primary:dbo.Invoices]
docs: [docs/order-architecture.md]
last_reviewed: "2026-01-15"
steps:
  - order: 1
    node: svc:order-api
    action: Validates request and persists order header to db:orders:primary:dbo.Orders.
    payload: CreateOrderRequest
  - order: 2
    node: broker:prod:/orders:cluster
    action: Routes OrderCreated event to orders.created queue.
    payload: OrderCreatedEvent
  - order: 3
    node: svc:billing-worker
    action: Consumes event and writes invoice entry to db:orders:primary:dbo.Invoices.
    payload: OrderCreatedEvent
```

---

## Step 2: Optional Read-Only Local Stdio MCP Server

Agents can read the YAML files directly, or you can wrap `<arch-kb-repo>/graph/`
with a small local read-only stdio MCP server (for example, Node.js 22+/24 native
TypeScript or Python with the official MCP SDK) exposing 6 bounded central-KB
tools:

| Tool | Purpose |
| --- | --- |
| `get_kb_info()` | Root-only handshake returning `{ repo_root }` (no graph data) so clients confirm the live server matches the selected checkout before querying. |
| `get_landscape(include_infra?)` | Level 1 overview: acronyms, systems by kind, deployed infrastructure & constraints, named flows. |
| `resolve_term(term)` | Fuzzy acronym/alias/node/table resolver returning canonical IDs, repos, anchors, and doc paths. |
| `impact_analysis(entity, category?, direction?, depth?)` | Bounded BFS (`depth` 1..5; `direction` defaults to `"both"` to walk shared auth/config hubs) with pre-BFS `data` vs `runtime` edge filtering. |
| `trace_flow(query, direction?)` | Ordered end-to-end lineage steps, payloads, tables, code anchors, and docs. |
| `read_doc(path, heading?, max_chars?)` | Bounded reader restricted to an explicitly approved published-document subtree (for example, `docs/` only) or published-doc allowlist inside `<arch-kb-repo>`, with canonical-path containment. |

Required MCP server guardrails:
- **Fail-closed hot reload & path containment (mandatory):** rescan the full
  `graph/` and `graph/flows/` file inventory on every lookup, enforce
  canonical-path containment inside `<arch-kb-repo>` before reading or hashing any
  file (rejecting symlinks or Windows junctions that escape `<arch-kb-repo>`,
  including through parent directories), key the parsed YAML cache by the sorted
  file paths plus SHA-256 content hashes of every file in that snapshot (so added,
  removed, or same-second edited files always invalidate the cache), and run the
  full fail-closed graph validator on the exact snapshot served — returning an
  explicit validation error rather than serving partial or stale results when
  invalid.
- **Validation tests (mandatory):** validate schema (Zod/Pydantic), required files
  (`manifest.yaml`, `glossary.yaml`, `infrastructure.yaml`, `nodes.yaml`,
  `edges.yaml`), `manifest.yaml` flow inventory, globally unique IDs across
  `nodes.yaml`, `infrastructure.yaml`, and `flows/*.yaml` (rejecting duplicate flow
  IDs), valid edge and flow endpoints, existing `docs:` paths inside the approved
  published-document subtree, secret-pattern hygiene, path-traversal denial, and
  denial of unpublished in-repo files on `read_doc`.
- **Scoped registration & privacy boundary:** for **private** KBs, prefer
  repository- or workspace-scoped MCP registration (for example, `.mcp.json`
  inside authorized private workspaces or session-scoped `--additional-mcp-config`)
  rather than user-wide registration, so private topology tools are not exposed
  inside unrelated public repositories. Because changing working directories
  inside an existing agent session retains previously loaded instructions and
  running MCP servers, **always start a fresh agent session** when switching from
  an authorized private workspace to a public or unauthorized repository. Use
  `"deferTools": "never"` and an explicit read-only `tools` allowlist only within
  that authorized scope, and confirm authorization for the KB, active session, and
  every output/concept destination before retrieving private data.
- **Federated extension boundary:** keep this starter MCP scoped strictly to
  `<arch-kb-repo>`. If a team later adds a federated data-catalog or concept-map
  query tool reading external repo-local maps, define explicit target-repo
  authorization, privacy classification, and snapshot-validation checks for those
  external files before exposing the tool.

Example workspace-scoped MCP configuration (`.mcp.json` in an authorized
workspace, or user-level `~/.copilot/mcp-config.json` only on machines dedicated
exclusively to authorized repos for that KB):

```json
{
  "mcpServers": {
    "arch-kb": {
      "type": "local",
      "command": "node",
      "args": ["<path-to-arch-kb-repo>/local-mcp/src/server.ts"],
      "env": {
        "ARCH_KB_REPO_ROOT": "<path-to-arch-kb-repo>"
      },
      "tools": [
        "get_kb_info",
        "get_landscape",
        "resolve_term",
        "impact_analysis",
        "trace_flow",
        "read_doc"
      ],
      "deferTools": "never"
    }
  }
}
```

---

## Step 3: Install the Skill and Proactive Routing Rules

### 3.1 Install the skill

- **Repository scope (explicit invocation only):** `.agents/skills/arch-kb/` is
  tracked in this template with explicit-only invocation metadata for both clients
  (`disable-model-invocation: true` in `SKILL.md` for Copilot CLI, and
  `policy.allow_implicit_invocation: false` in `agents/openai.yaml` for Codex), so
  it never activates automatically in checkouts that have not adopted an
  architecture KB. Invoke it explicitly as `/arch-kb capture <topic>` in Copilot
  CLI or `$arch-kb capture <topic>` in Codex. In YAML-only mode, supply the KB
  path via `--repo <path>`, set `ARCH_KB_REPO_ROOT`, or run inside the KB
  repository where `graph/` lives; if unset, the skill asks for the path before
  writing. When `--repo <path>` targets a different checkout than a configured MCP
  server's `ARCH_KB_REPO_ROOT`, the skill reads YAML directly from the selected
  checkout rather than querying the mismatched server.
- **Global scope (across all repositories on a developer machine):** copy the
  `.agents/skills/arch-kb/` folder (`SKILL.md` and `agents/openai.yaml`) into your
  agent client's global skills directory (for example `~/.copilot/skills/arch-kb/`
  or `~/.codex/skills/arch-kb/`). Keep `<arch-kb-repo>` dynamic inside `SKILL.md`
  and set your default KB checkout via `ARCH_KB_REPO_ROOT` (or your opt-in routing
  block) so explicit `--repo <path>` overrides always resolve to the requested
  checkout.

### 3.2 Add the managed routing & habit-builder block

To make agents consult the KB proactively and remind you when new architecture or
concept knowledge should be captured, add the managed block below to **repository-
or workspace-scoped** instructions inside authorized workspaces (for example,
`.github/copilot-instructions.md` or `AGENTS.md` in private repos that belong to
that KB). **Do not put private system names, internal broker/database names, or
private KB paths into user-global instructions** (`~/.copilot/copilot-instructions.md`),
because user-global instructions are loaded into unrelated public sessions before
authorization checks run; keep any user-global block strictly generic and free of
internal names and paths (only dedicated machines whose sessions are exclusively
authorized for that KB may place private routing details globally):

```markdown
<!-- arch-kb:start -->
# Architecture Knowledge Base Routing

When a task inside this authorized workspace involves cross-repo systems, acronyms,
or seams (<list key systems, brokers, databases, and shared config files only in
workspace- or repo-scoped instructions for authorized repos>), consult the team's
architecture KB at `<arch-kb-repo>` before proposing an architecture, auth, broker,
schema, or cross-repo plan. First confirm authorization for `<arch-kb-repo>`, the
active agent session, and every output destination **before** performing any
private KB lookup or read (do not load private topology into unauthorized
sessions). If an already-trusted, adoption-verified scoped `arch-kb` MCP server is
available, run one root-only handshake (`get_kb_info()`, returning only
`{ repo_root }`) and use MCP lookup tools **only** when its live canonical
`repo_root` matches `<arch-kb-repo>`; otherwise bypass MCP, run an approved
fail-closed validator for `<arch-kb-repo>`, and read only bytes matching its
verified file digests (`graph/*.yaml` and `graph/flows/*.yaml`, discarding and
re-validating if any file changes). If validation fails, no approved validator is
configured, or the MCP server returns a validation error, stop and report the
error rather than proceeding on partial or invalid data:

1. **Level 1 — System-wide feature:** Call `get_landscape(include_infra=true)` and
   `trace_flow(...)` (or read `graph/infrastructure.yaml`, `graph/glossary.yaml`,
   and the relevant `graph/flows/*.yaml`). Design strictly with deployed
   infrastructure and constraints.
2. **Level 2 — Local service scope:** Call `impact_analysis(entity, depth=1)` (or
   inspect the node in `graph/nodes.yaml` and its 1-hop entries in `graph/edges.yaml`)
   without loading unrelated subsystems.
3. **Level 3 — Small / single-API change:** Call `resolve_term(...)` (or search
   `graph/glossary.yaml` / `graph/nodes.yaml`) only if touching an external seam;
   skip for purely internal refactors.
4. **Auth, config/plugin, broker, or data lineage changes:** Run
   `impact_analysis(entity, category="runtime", direction="both", depth=3)` for
   runtime blast radius (walking shared credentials/config hubs in both directions)
   and `trace_flow(query)` for data lineage (or trace `category: runtime` edges
   bidirectionally in `graph/edges.yaml` and data lineage in `graph/flows/*.yaml`).
   Verify returned code anchors against live source files.
5. **Proactive Capture & Concept Suggestions (Habit Builder — Never Auto-Write):**
   While working on a task, watch for (a) unmapped acronyms/components/seams, new
   or changed cross-repo/data source flows, or drifted KB entries; or (b) domain
   concepts / business rules the user defines or refines (metric definitions,
   grain, status rules, implementation boundaries). When detected, append a short
   **Suggested KB Capture** note (2–4 lines) naming the exact command
   (`/arch-kb capture <topic>` in Copilot CLI or `$arch-kb capture <topic>` in
   Codex, or `refresh`), any `<repo>/docs/concept/<concept-slug>.md` concept doc,
   and the 1–3 concrete items to record. Skip for routine local bug fixes or
   already-documented knowledge. Wait for user confirmation before writing.
<!-- arch-kb:end -->
```

Verify installation in your agent CLI (for example, GitHub Copilot CLI; omit
`copilot mcp get arch-kb` in a YAML-only setup without an MCP server):

```sh
copilot instruction list
copilot skill list
copilot mcp get arch-kb   # only when the optional local MCP server is installed
```

---

## Step 4: Scale Recursively and Align Domain Concepts

Do **not** dump repo-internal classes, high-volume analytics tables, or business
metric definitions directly into `<arch-kb-repo>/graph/nodes.yaml`. Keep layers
separated by blast radius:

```text
Level 1 — Central System Hub (<arch-kb-repo>/graph/)
  Maps ONLY cross-boundary seams: apps, services, queues, shared DB/storage, auth/config.
  │
  ├── Thin Bridge (graph/data-bridge.yaml referencing canonical node IDs)
  │     └── Level 2 — Repo-Local Data Catalogs (<data-repo>/graph/current-data-map.yaml)
  │           Auto-extracted tables/pipelines + hand-curated concept index (concepts.yaml)
  │
  └── Repo-Local Concept Docs (<repo>/docs/concept/<concept-slug>.md)
        Source of truth for business rules, grain, examples, and implementation status.
```

### Starter Domain Concept Template (`docs/concept/<concept-slug>.md`)

Use a portable kebab-case filename slug (for example, `docs/concept/net-revenue.md`)
so paths remain valid on Windows and POSIX, and prefix the canonical graph ID with
`concept:` (for example, `concept:net-revenue`):

```markdown
# <Concept Name>

- **Concept ID:** `concept:<concept-slug>`
- **Domain:** <Business domain -> sub-domain>
- **Status:** Business rule documented; not yet implemented | Implemented

## Definition

Clear statement of what the metric/entity counts or represents, its exact grain
(for example, one value per canonical entity ID), and any non-additive caveats.

## Rules & Status Mapping

| Input / Condition | Output / Status | Meaning |
| --- | --- | --- |
| ... | ... | ... |

## Relationships

| From | Relationship | To |
| --- | --- | --- |
| Canonical entity | Groups | Historical records |

## Boundary & Lineage

- **Explicit non-responsibilities:** what this concept does NOT change or decide.
- **Data source(s):** upstream tables/events.
- **Intended consumer(s):** downstream gold tables, APIs, or dashboards.
```

---

## Step 5: Maintenance, Validation & Privacy Checklist

- **Grow incrementally:** capture findings right after finishing a feature,
  investigation, or design session using `/arch-kb capture <topic>` (or act on the
  agent's **Suggested KB Capture** note). Avoid bulk-migrating stale legacy docs.
- **Reconcile drift:** run `/arch-kb refresh <topic>` whenever directories,
  namespaces, or schemas move; never silently rebind ambiguous symbols.
- **Fail-closed validation before commit:**
  - **YAML-only setup (no MCP server):** create and run a fail-closed validator
    script inside `<arch-kb-repo>` (for example, `<arch-kb-repo>/scripts/validate_graph.py`)
    that confirms its effective target root matches the selected `<arch-kb-repo>`
    checkout, enforces canonical-path containment before reading or hashing any
    file (rejecting symlinks or Windows junctions escaping `<arch-kb-repo>`,
    including through parent directories), emits the verified file inventory plus
    SHA-256 content digests (or
    an immutable snapshot so subsequent native reads confirm the exact bytes
    validated, discarding and re-validating if anything changes), and exits
    nonzero on missing or unreadable required graph files (`manifest.yaml`,
    `glossary.yaml`, `infrastructure.yaml`, `nodes.yaml`, `edges.yaml`), missing
    or unreadable `graph/flows/` directory or flow files when `manifest.yaml`
    declares non-empty `flows` (permitting an absent `graph/flows/` directory
    **only** when `manifest.yaml` declares `flows: []`, since Git does not track
    empty directories), mismatches against `graph/manifest.yaml`'s required
    `flows` inventory, invalid
    YAML syntax, schema violations against a defined fail-closed schema (required
    fields and enums for `category: data | runtime`,
    `confidence: declared | static | observed`, `id_scheme`, and flow step order),
    duplicate IDs across `nodes.yaml`, `infrastructure.yaml`, and `flows/*.yaml`
    (rejecting duplicate flow IDs), unresolved `infrastructure.yaml` (`node_id`),
    `edges.yaml` (`from`/`to`), `glossary.yaml` (`node_ids`), or `flows/*.yaml`
    (`steps[].node` and `tables[]`) IDs, missing `docs:` paths inside
    `<arch-kb-repo>`, or secret patterns. On failure, report affected files,
    preserve unrelated edits, and do not commit.
  - **Optional MCP setup:** run that same fail-closed validator directly against
    the selected `<arch-kb-repo>/graph/` checkout (never rely on fixture-only MCP
    unit tests alone), supplemented by `<arch-kb-repo>/local-mcp` tests covering
    duplicate flow ID rejection, `read_doc` path-traversal protection, and live
    stdio tool round-trips.
- **Destination privacy, withdrawal & rollback:** confirm `<arch-kb-repo>` and any
  target concept repo have the right visibility/authorization before writing
  private company topologies, internal hostnames, or proprietary business rules —
  `tools/check_privacy.py` guards evidence paths/signatures, not semantic topology
  prose. Never write internal topology into a public repository or into
  `agent-dev-template` evidence archives. If accidental private content is written
  locally, stop publication immediately: remove it from the working tree, unstage
  it from the Git index, drop or amend any unpushed local commits carrying it, and
  verify `git status`, `git diff --cached`, and outgoing commits are clean before
  pushing. If already pushed, stop and follow explicit withdrawal/history-cleanup
  procedures. See [privacy policy](PRIVACY.md).
