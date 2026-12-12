# MTI 360 — DEVELOPMENT-STATUS.md

## Live Development Status & Execution Tracker

**Product:** MTI 360  
**Positioning:** The Complete Growth & Operations Platform for Maritime Training Institutes  
**Tagline:** Acquire Students. Simplify Operations. Grow Your Institute.  
**Document:** `DEVELOPMENT-STATUS.md`  
**Version:** 1.0  
**Status:** Development Tracking Baseline

---

# 1. PURPOSE

This document is the **live implementation status** of MTI 360.

It records:

- what has been implemented
- what is currently being developed
- what has been verified
- what is blocked
- what remains
- what should be implemented next

This document must be updated throughout development.

---

# 2. IMPORTANT DISTINCTION

```text
TASKS.md
    ↓
What should be built

DEVELOPMENT-STATUS.md
    ↓
What has actually been built and verified
```

Do not use this document as a second task specification.

Do not copy the complete task descriptions from `TASKS.md`.

---

# 3. SOURCE DOCUMENTS

Development must remain aligned with:

```text
PRD.md
APP-FLOW.md
ARCHITECTURE.md
PLATFORM-ADMIN.md
DESIGN-SYSTEM.md
UI-SCREENS.md
CLAUDE.md
TASKS.md
DEVELOPMENT-STATUS.md
```

---

# 4. STATUS DEFINITIONS

Use only:

| Status | Meaning |
|---|---|
| `NOT_STARTED` | Work has not started |
| `IN_PROGRESS` | Currently being implemented |
| `BLOCKED` | Cannot continue because of a dependency/problem |
| `READY_FOR_REVIEW` | Implementation completed and awaiting review |
| `COMPLETED` | Implemented and verified |
| `DEFERRED` | Intentionally postponed |

---

# 5. CURRENT PROJECT STATUS

## Overall Status

```text
IN_PROGRESS
```

## Current Phase

```text
PHASE 02 — ADMISSIONS MVP (re-sequenced, L1; TASKS.md "Re-sequencing after Phase 01")
Active slice: 02-C Onboarding enablers (§9A, §10 T02-04, §11)
```

## Current Milestone

```text
M0 — Foundation Ready: reached 2026-09-30 (Phase 00 complete)
M1 — Secure SaaS Foundation (Phase 01): Phase 01 complete per L1 (2026-10-08; last
     merge PR #31, 9009db5). The D18 Chromium journeys stay deferred (T01-10).
Next: no milestone ID covers the re-sequenced Phase 02 Admissions MVP. M2 is
     defined as the original Phase 02 (Platform Control Plane); see
     docs/architecture/requirements-traceability.md, open tracker items.
```

## Overall Completion

```text
Not expressed as a percentage: no agreed weighting exists (§42.3).
Evidence-based counts (2026-10-28):
  Phase 00            10 / 10 tasks COMPLETED, plus the corrective T00-10A
  Phase 01            10 / 11 tasks COMPLETED; T01-10 READY_WITH_D18_DEFERRED (merged by PR #31)
  Phase 02 MVP (L1)   02-1, 02-2 COMPLETED; 02-5 merged (PR #34), verification outstanding;
                      02-C IN_PROGRESS (uncommitted); 02-3 COMPLETED (seed commands and
                      automated verification, 2026-10-31; uncommitted; browser walkthrough
                      pending); 02-4 IN_PROGRESS (uncommitted, 2026-11-01; automated
                      tests and browser E1-E12 pass; E13 pending); 02-6 IN_PROGRESS
                      (2026-11-20, uncommitted; implemented, seeded, all automated
                      tests pass, browser-verified on the disposable database;
                      not committed, no CI, development database not migrated)
  Phases 03 – 17      no task COMPLETED (§10, §11 and later sections)
  UI screens          43 of 217 defined entries built and merged (one partial),
                      8 in progress, 0 browser-verified (§27)
```

> The percentage must be updated only from actual completed work. Do not estimate completion merely from the number of files or screens generated.

> **2026-10-28 (R0 tracker correction):** the trackers are aligned with git. Finance-lite was merged by PR #34 (`a5bd01a`, 2026-10-11); T01-09B, T01-09C and the T01-10 commits were merged by PR #31 (`9009db5`, 2026-10-07). No CI result for either PR is recorded here. Requirement and screen traceability: [docs/architecture/requirements-traceability.md](docs/architecture/requirements-traceability.md).

> **2026-10-11 (02-5 Finance-lite in progress):** the backend API (16 routes) is committed on `feat/phase-02-5-finance-lite`, and the frontend screens (FIN-02 … FIN-08, print views, Student 360 Fees) are implemented and unit-tested locally. Not merged, not pushed, no CI run. Update (second session): the financial-integrity tests and the development seed are committed and tested locally (`1cfc137`, `a03399e`); CI and the D18 browser journeys are outstanding (§9A, 02-5). **Superseded:** merged to `main` by PR #34 (`a5bd01a`, 2026-10-11); the CI result and the D18 journeys are still not recorded.

> **2026-10-10 (merge and Finance-lite decisions):**
>
> - **Merged:** Phases 02-1 and 02-2 are merged to `main` by PR #32 (merge commit `2ea72f6`). CI on `2ea72f6` passed, including the PostgreSQL integration tests (`REQUIRE_DATABASE_TESTS=1`). CodeQL passed on the PR head `230dee2`.
> - **Not verified:** the D18 Chromium journeys have not run, and the local `api`/`frontend` images predate T01-04 (§9A).
> - **Next:** slice **02-5 Finance-lite** is approved for implementation planning, delivered ahead of 02-3 and 02-4 ([ADR-0022](docs/adr/0022-finance-lite.md)). It is **not implemented**.
> - The percentage above is not recalculated.

> **2026-10-08 (Phase 02-1):** the first business slice, Courses + Lead Management, is implemented on `feat/phase-02-1-courses-leads` and `READY_FOR_REVIEW` (not merged; pushed as PR #32; CI at `9f1da62`: backend, frontend, docker, repo, secrets and both audits passed, CodeQL failed with three alerts fixed in `4367542` (local, re-run pending)). It is the first product functionality. The percentage above is not recalculated: no agreed weighting exists, and the slice is not merged or CI-verified.

> **2026-10-10 (Phase 02-2):** Applications → Documents → Admission → Student is implemented on the same branch (`5e755be` … `f190924`, plus the review fixes `8bc77c1` and `de005f8` for PDF upload validation and `4367542` for the CodeQL alerts). It is `READY_FOR_REVIEW` (not merged; pushed as PR #32; CI at `9f1da62`: backend, frontend, docker, repo, secrets and both audits passed, CodeQL failed with three alerts fixed in `4367542` (local, re-run pending)): the latest backend suite, at `4367542` with database tests required against `mti360_test` and S3 configured, gave 1198 passed, 0 failed, 0 skipped, and `alembic check` is clean (§9A). The Chromium journeys have not run. The percentage above is not recalculated.

> **2026-09-30:** Phase 00 is `COMPLETED`: T00-01 … T00-10A are merged to `main` (T00-02 via PR #1, T00-03 via PR #3, T00-04 via PR #4, T00-05 via PR #5, T00-06 via PR #6, T00-07 via PR #7, PR #8 and PR #9, T00-08 via PR #10, T00-09 via PR #11, T00-10 via PR #12, T00-10A via PR #13). Phase 01 is `IN_PROGRESS`: the T01-00 architecture review is approved (D1–D22 with the D10 and D14 amendments) T01-01 (Backend, Database & API Foundation) is `COMPLETED` (PR #14), and T01-02 (Audit Foundation) is `COMPLETED` (PR #16). T01-03 (Tenancy Core) is `COMPLETED` (PR #19). T01-04 (Tenant Identity & Authentication) is `COMPLETED` (PR #20). T01-05 (Authorization & RBAC) is `COMPLETED` (PR #21). T01-06 (Platform Identity & MFA) is implemented and `READY_FOR_REVIEW` on `feat/T01-06-platform-identity-mfa` (not merged). T01-07 (Platform Administration Foundation) is implemented and `READY_FOR_REVIEW` on `feat/T01-07-platform-administration` (not merged). T01-08 (Tenant Administration Foundation) is implemented and `READY_FOR_REVIEW` on `feat/T01-08-tenant-administration` (not merged). All are infrastructure only: database access, migrations, request context, error envelope, logging, realm routers, the append-only audit table with its writers, the `tenants` and `campuses` tables with their isolation layers, the tenant authentication backend, and the permission catalogue, roles and authorization layer (no screens). No business tables and no product functionality exist yet, so product implementation completion remains 0%.

---

# 6. CURRENT OBJECTIVE

The immediate objective is:

> Establish the MTI 360 technical foundation and prepare the project for secure multi-tenant implementation.

The immediate implementation sequence is:

```text
Repository
    ↓
Development Environment
    ↓
Docker
    ↓
Environment Configuration
    ↓
CI Foundation
    ↓
Design Tokens
    ↓
Core Components
    ↓
Application Shell
    ↓
Responsive Foundation
    ↓
Accessibility Foundation
    ↓
Authentication
    ↓
Multi-Tenancy
```

---

# 7. MASTER PHASE STATUS

| Phase | Description | Status |
|---|---|---|
| 00 | Foundation | `COMPLETED` |
| 01 | Authentication & Multi-Tenancy | `COMPLETED` per L1 (2026-10-08): every T01 task merged, the last by PR #31 (`9009db5`). T01-10 is `READY_WITH_D18_DEFERRED`; the D18 Chromium journeys were not run (§9) |
| 02 | Admissions MVP (re-sequenced, L1) — 02-1 Courses + Leads, 02-2 Applications → Student, 02-5 Finance-lite (ADR-0022), 02-C onboarding enablers | `IN_PROGRESS` (02-1 and 02-2 `COMPLETED`, merged by PR #32; 02-5 merged by PR #34 (`a5bd01a`), `IN_PROGRESS` until CI and D18 are recorded; 02-C `IN_PROGRESS`, uncommitted; §9A) |
| 02 (original) | Platform Control Plane (after the MVP, except 02-C) | `NOT_STARTED` |
| 03 | Tenant Foundation | `IN_PROGRESS` (T03-03, T03-04 and T03-05 through the 02-C tenant part; uncommitted, not browser-verified; §11) |
| 04 | Admissions | `NOT_STARTED` |
| 05 | Academics | `NOT_STARTED` |
| 06 | Finance | `NOT_STARTED` |
| 07 | Compliance | `NOT_STARTED` |
| 08 | Placement | `NOT_STARTED` |
| 09 | Communication | `NOT_STARTED` |
| 10 | Automation | `NOT_STARTED` |
| 11 | AI | `NOT_STARTED` |
| 12 | Analytics | `NOT_STARTED` |
| 13 | Student Portal | `NOT_STARTED` |
| 14 | Public Website | `NOT_STARTED` |
| 15 | SaaS Billing & Operations | `NOT_STARTED` |
| 16 | Security & Hardening | `NOT_STARTED` |
| 17 | Production Readiness | `NOT_STARTED` |

---

# 8. PHASE 00 — FOUNDATION

## Phase Status

```text
COMPLETED
```

## Phase Completion

```text
10 / 10 tasks completed (T00-01 … T00-10 COMPLETED); corrective task T00-10A COMPLETED
```

---

### T00-01 — Repository Structure

**Status:** `COMPLETED` (reviewed; merged to `main` at `914729b`)

**Implementation:**

```text
Repository hygiene: .gitignore, .gitattributes (LF), .editorconfig
Baseline tags (local): spec-baseline-v1 -> 8f0473c, marketing-site-v1 -> 411ef3b
Tracked top-level directories with READMEs:
  frontend/ backend/ database/ infrastructure/ tests/ docs/ scripts/
Environment templates (placeholders only):
  .env.example, backend/.env.example, frontend/.env.example
ADRs: docs/adr/0001-0006
Architecture notes: docs/architecture/repository-structure.md,
  tenancy.md, security.md, spec-inconsistencies.md
README.md rewritten; targeted T00-01 notes added to ARCHITECTURE.md,
  TASKS.md, CLAUDE.md
No application framework, package manifest, Dockerfile, migration,
component, endpoint or business module was created.
```

**Verification:**

```text
git add --renormalize . -> no changes
.env / backend/.env / frontend/.env.local -> ignored (git check-ignore)
*.example files and root landing files -> not ignored
Marketing website SHA-256 (working tree) identical before and after:
  index.html  26343c176523f9740b8c92731262602938cdafb3acb6954035d0112a69cee6a3
  app.js      daab7a05898aad0c1eae622e81c59984476e4d832689a2b180e9a669e413138d
  styles.css  46aa3641042f50d3d66bd81d0072766667bf611a2b9ccfc625481b6ba7eb5e2d
git diff spec-baseline-v1 -- index.html app.js styles.css -> empty
No node_modules, .venv, build output, dumps, credentials or API keys
```

**Notes:**

```text
"Repository builds successfully" (T00-01 DoD) is not applicable until
T00-02 creates a buildable project (amended in TASKS.md).
Awaiting review before the main-branch step (create main from the
reviewed commit; set default branch; branch protection).
Tags are local only; nothing has been pushed.
```

---

### T00-02 — Development Environment

**Status:** `COMPLETED` (merged to `main` via PR #1, merge commit `03b3bec`)

**Implementation:**

```text
Pins: .nvmrc 24.21.0; packageManager pnpm@11.28.0; engines >=24.15.0 <25;
  backend/.python-version 3.14; uv required-version >=0.12.19,<0.13
Workspace: pnpm-workspace.yaml (frontend only), root package.json scripts
  (no dependencies, no orchestration tool), shellEmulator for portable scripts
Frontend: Next.js 16.3.5, React 19.2.8, TypeScript 6.0.3, ESLint 9.39.5
  (next core-web-vitals + typescript, type-aware rules, jsx-a11y, import
  order), Prettier 3.9.8, Vitest 4.1.11 + jsdom + Testing Library;
  layout.tsx + neutral page.tsx + one smoke test
Backend: FastAPI 0.141.1, uvicorn 0.53.0, Pydantic 2.13.5,
  pydantic-settings 2.15.0; Ruff 0.16.8, mypy 2.3.1 (strict), pytest 9.1.1
  (AnyIO plugin); create_app(), Settings, GET /health; 7 smoke tests
Supply chain: 7-day cooldown (pnpm minimumReleaseAge, uv exclude-newer),
  dependency build scripts blocked (strictDepBuilds; unrs-resolver reviewed
  and disallowed), frozen/locked installs, uv run --locked
Not added (D5): SQLAlchemy, Alembic, asyncpg, Redis, S3 client
Docs: docs/architecture/toolchain.md; README, frontend/backend READMEs,
  repository-structure.md, security.md, ARCHITECTURE §5 note, TASKS
```

**Verification:**

```text
pnpm bootstrap (frozen/locked) -> OK
pnpm check -> PASS (check:landing, format:check, lint, typecheck,
  test [vitest 1 passed, pytest 7 passed], build)
pnpm dev (FRONTEND_PORT=3100 API_PORT=8100) -> frontend 200, /health 200
  {"status":"ok"}, no Server / X-Powered-By headers; process tree stopped
  cleanly, ports released
Marketing website files identical to marketing-site-v1 (SHA-256 unchanged)
```

**Notes:**

```text
Local Node is 24.15.0 (accepted by engines); .nvmrc pins 24.21.0 for CI and
Docker. Ports 3000/8000 are occupied on this machine by another project's
Docker containers, hence FRONTEND_PORT / API_PORT overrides.
npm marks ESLint 9 as no longer supported; ESLint 10 remains blocked by
Next.js lint plugin peer ranges (see toolchain.md §3).
`next dev` writes frontend/AGENTS.md and frontend/CLAUDE.md when it detects
an AI agent; not committed — decision pending.
```

---

### T00-03 — Docker Development Environment

**Status:** `COMPLETED` (merged to `main` via PR #3, merge commit `c7b769b`)

**Implementation:**

```text
compose.yaml (project "mti360"; all host ports 127.0.0.1; volumes mti360_*)
  infra: postgres (pgvector/pgvector:0.8.6-pg18-trixie, PG 18.6, pgvector
         not enabled), redis (redis:8.8-alpine), object-storage (SeaweedFS
         4.47, authenticated S3 API only) + one-shot object-storage-init
         (private bucket), mailpit (axllent/mailpit:v1.31)
  app:   api (mti360-api:local), frontend (mti360-frontend:local) —
         read-only rootfs, cap_drop ALL, no-new-privileges, non-root
database/init/01-roles.sh: mti_owner / mti_app / mti_readonly
infrastructure/object-storage/create-bucket.sh
backend/Dockerfile + .dockerignore (uv 0.12.19, python:3.14.7-slim, uid 10001)
frontend/Dockerfile + Dockerfile.dockerignore (node:24.21.0-trixie-slim,
  pnpm 11.28.0, Next.js standalone, uid 1000)
Root scripts: infra:up, infra:down, infra:reset, infra:logs, stack:up
Deferred (D4): migrate (Alembic), worker + queue library
```

**Verification:**

```text
docker compose config: valid; missing .env -> clear "required variable" error
pnpm infra:reset: removed only mti360 containers, network, volumes
pnpm infra:up from empty volumes: exit 0 (~8 s), all healthy
Roles: no SUPERUSER/CREATEDB/CREATEROLE/REPLICATION/BYPASSRLS; mti_owner owns
  database + public schema; default privileges as designed; wrong password
  rejected via Compose network and host port; runtime roles cannot CREATE;
  0 tables, extensions = plpgsql only, 0 RLS policies
Redis PONG (8.8.3); S3 bucket exists, anonymous 403, signed + presigned OK,
  wrong secret rejected; Mailpit readyz OK, UI 200
Native backend 127.0.0.1:8100/health 200; native frontend on 3100 served
  (see Notes)
pnpm stack:up: exit 0; api /health 200 (uid 10001), frontend 200 (uid 1000);
  read-only rootfs, caps dropped; no privileged / host network / docker socket
pnpm infra:down kept volumes; restart did not re-run role bootstrap
pnpm check: PASS; marketing website SHA-256 unchanged
ACRS containers/volumes/networks unchanged by MTI 360 commands
```

**Notes:**

```text
`docker compose up --wait` exits 1 when a one-shot container has exited (even
with code 0), so infra:up / stack:up run the bucket init as a separate
`run --rm` step. PostgreSQL's upstream image trusts connections made inside
the container itself; all external connections require passwords.
Native frontend verification on 3100 used a developer-started `next dev`
(Next.js allows one dev server per project directory).
```

---

### T00-04 — Environment Configuration

**Status:** `COMPLETED` (merged to `main` via PR #4, merge commit `09a7413`)

**Implementation:**

```text
backend/app/core/config.py: Settings types every backend/.env.example
  variable (SecretStr for secrets; hide_input_in_errors); source policy
  (backend/.env read only in development; APP_ENV never from .env);
  per-environment rules raising a value-free ConfigurationError;
  load_settings() / get_settings()
backend/app/main.py: fail-fast contract documented (behaviour unchanged)
frontend/src/lib/env.ts: server-only env contract (APP_ENV, API_BASE_URL;
  NEXT_PUBLIC_APP_NAME the only public value); server-only@0.0.1 added
scripts/check-env.mjs + `pnpm check:env` (in `pnpm check`)
Env templates: comments only ([staging/production] markers, source policy)
docs/architecture/environments.md: environment matrix and decisions D1-D5
Not added (out of scope): DB engine/connection/schema/migrations, Redis/S3/
  SMTP clients, sessions/CSRF/auth/tenancy, CORS middleware, Docker changes
```

**Verification:**

```text
Backend: 139 pytest tests pass (rule matrix per environment with passing and
  failing cases; secret masking in errors/repr/JSON/logs; .env ignored in
  test/staging/production; template <-> Settings consistency). Mutation
  check: disabling the .env policy makes the isolation tests fail.
Frontend: 18 vitest tests pass; a temporary Client Component importing
  env.ts fails `next build` ("depends on server-only"); a temporary Server
  Component import builds. Both probes deleted.
pnpm check:env: passes on the repo; fails for all 8 defect fixtures (tracked
  .env and .env.local, secret and URL password in a template, secret-like
  NEXT_PUBLIC_ in a template and in source, drift both ways); no values printed.
Native API, broken production env: exit 1, rules listed, 0 value leaks.
Native API, valid production env (fake values): /health 200, /docs 404,
  /openapi.json 404. Native API with zero configuration: /health 200, /docs 200.
pnpm stack:up: exit 0; api (APP_ENV=development, no .env in image) /health
  200; frontend 200. api image with APP_ENV=production and no config: exit 1.
pnpm check: PASS. Landing page SHA-256 unchanged. ACRS unchanged.
```

---

### T00-05 — CI Foundation

**Status:** `COMPLETED` (merged to `main` via PR #5, merge commit `e335502`)

**Implementation:**

```text
.github/workflows/ci.yml: PR/push to main + dispatch; ubuntu-24.04;
  contents: read; no secrets; persist-credentials: false; superseded PR
  runs cancelled. Parallel jobs calling the existing root scripts:
  repo (check:landing, check:env, actionlint), frontend (frozen install,
  format, lint, typecheck, tests, build), backend (uv sync --locked,
  check:lock, ruff format/lint, mypy, pytest), secrets (gitleaks full
  history + self-test), docker (both images built, not pushed; API smoke
  test; production fail-fast; compose config). ci-ok = single required
  status, passes only when all five jobs succeed.
.github/workflows/codeql.yml, audit.yml: reporting only (not in ci-ok)
.github/dependabot.yml: github-actions, docker, docker-compose only
  (monthly, grouped, 7-day cooldown, no majors, holds); npm/uv not enabled
.gitleaks.toml: default rules + one exact path AND exact value allowlist
scripts/ci/: install-tool.sh (pinned, SHA-256 verified), gitleaks-selftest.sh,
  docker-smoke.sh
package.json: format:check:frontend, format:check:backend, check:lock
docs/architecture/ci.md: architecture, security model, pins, Dependabot
  scope, local reproduction, future branch-protection ruleset (not applied)
Actions pinned by SHA: checkout v7.0.1, setup-node v7.0.0, setup-uv
  v10.1.0, codeql-action v4.38.1 (all released >= 7 days before pinning)
```

**Verification:**

```text
Local only (GitHub verification after push). pnpm check: PASS
  (18 frontend + 139 backend tests, next build). actionlint 1.7.12: clean
  (Linux run with shellcheck 0.9.0); shellcheck 0.10.0 on scripts/ci: clean.
  Dependabot and workflow files valid against their JSON schemas.
gitleaks 8.30.1 full history (--all): baseline 2 findings, both the
  documented fake TEST_CSRF_SECRET; with the allowlist: no leaks.
  Self-test 4/4 (detected, other value in allowlisted file detected,
  documented value elsewhere detected, documented value in its file clean).
install-tool.sh: linux-x64 and windows-x64 checksums verified against the
  downloaded archives; a corrupted expected hash aborts before extraction.
Docker: both :ci images build; smoke test /health 200 {"status":"ok"},
  HEALTHCHECK healthy; APP_ENV=production without config exits 1 with a
  value-free ConfigurationError; compose config valid (and fails without
  the required variables). Clean-clone rehearsal of every job: PASS.
pnpm audit and pip-audit 2.10.1: no known vulnerabilities.
Landing page SHA-256 unchanged. ACRS unchanged (listing comparison).
```

---

### T00-06 — Design Token Foundation

**Status:** `COMPLETED` (merged to `main` via PR #6, merge commit `0f4346b`)

**Implementation:**

```text
frontend/src/design-system/tokens/: primitives.css (DESIGN-SYSTEM.md §6-§8
  palette verbatim + documented derived mixes; only raw colours),
  semantic.css (§10 tokens + *-surface/*-text, link, focus-ring, elevation;
  Light and Dark mappings; no-JS fallback), tailwind.css (Tailwind v4
  @theme: defaults removed; semantic colour/elevation utilities; §18 type
  scale; 4px spacing; §34 radii; tablet/desktop/large breakpoints)
frontend/src/design-system/theme/: preference light|dark|system in
  localStorage "mti360.theme" (default system), pre-paint <head> script,
  ThemeProvider/useTheme (useSyncExternalStore; OS listener; cross-tab sync;
  storage-safe), ThemeSelector (fieldset + native radios)
frontend/src/design-system/typography/fonts.ts: self-hosted Inter variable
  (next/font/local; latin preloaded, latin-ext on demand)
app/layout.tsx + globals.css + neutral page.tsx wired to tokens and theme
Dependencies: tailwindcss 4.3.3, @tailwindcss/postcss 4.3.3,
  @fontsource-variable/inter 5.3.0 (no install scripts); postcss.config.mjs
Docs: design-tokens.md, ADR-0007, INC-12 decided, INC-17 recorded
```

**Verification:**

```text
pnpm check: PASS (frontend 193 tests: palette fidelity, derivations,
  Light/Dark parity, fallback == Dark, primitives-only references, Tailwind
  mapping/reset, WCAG 2.2 AA contrast in both themes, guard, theme runtime,
  pre-paint matrix, selector; backend 139). Guard negative check: planted
  raw colour, dark: utility and raw semantic value all fail the tests.
Built CSS: MTI 360 utilities only (no Tailwind default palette, sizes,
  radii, breakpoints); Inter latin + latin-ext emitted locally.
next start + curl: pre-paint script in <head>, font preload, no external
  or font-CDN URLs; fonts served 200 font/woff2.
Docker: frontend :ci image builds and runs healthy (hardened); API smoke
  test (docker-smoke.sh) passes.
Headless Chromium 1.63 (production image): 68/68 checks - Light and Dark
  at 390/768/1024/1440 (token backgrounds, Inter, no overflow, no console
  or hydration warnings, no external requests); pre-paint with app JS
  blocked; no-JS OS fallback; live System change; keyboard Tab + arrow with
  visible focus; cross-tab sync; reload without flash. Screenshots kept in
  the local scratchpad only.
Clean-clone frontend job rehearsal, gitleaks full history: PASS.
Landing page SHA-256 unchanged. ACRS unchanged (listing comparison).
```

---

### T00-07 — Core Component Library

**Status:** `COMPLETED` — **07A** merged to `main` via PR #7 (merge commit `8a370a4`); **07B** (forms) via PR #8 (`1b8740c`); **07C** (overlays, data, interaction controls) via PR #9 (`e69603e`). ChartCard and PermissionGate/AccessDenied are deferred (INC-19, INC-18).

**Implementation (07C):**

```text
Overlay infrastructure: shared surfaces (overlay.ts) and PanelDialog layout;
  07B Select/Combobox/DatePicker popovers use the shared surface (styling only)
Overlays: Dialog (Modal; sm/md/lg/xl), AlertDialog (Cancel focused, scrim
  does not dismiss), Popover, Tooltip, Drawer (left/right/top/bottom),
  DropdownMenu, ContextMenu (right-click, Shift+F10, ContextMenu key), Toast
  (React Aria UNSTABLE_Toast* behind the MTI 360 API; error/action toasts
  persist)
Data: DataTable (typed, controlled; sorting, single/multiple selection with
  indeterminate select-all, row actions, loading/empty/error, scroll or card
  layout on mobile), Pagination (en-IN numbers, page size, compact mobile)
Interaction controls: FilterBar (mobile bottom Drawer), Search, RadioGroup,
  Switch, TimePicker (ISO "HH:mm", en-IN 12-hour, no time zones)
Showcase: 07C sections (showcase-overlays.tsx) with a showcase-only toast region
No new dependencies, no new tokens, no 07A/07B public API changes
Docs: components.md contracts (3C), INC-18/19/20 updated, INC-24, INC-25
```

**Verification (07C):**

```text
pnpm check: PASS (frontend 482 tests, backend 139). Headless Chromium on
  the production image: 343/343 (07A/07B suites + Dialog, AlertDialog,
  Drawer, menus and Toast in Light/Dark at 390/768/1024/1440 with axe 0,
  viewport containment, focus trap/restore, Escape, no overflow, no console
  or hydration errors; tooltip, context menu keyboard, DataTable sorting/
  selection/actions/states, pagination, mobile FilterBar, 44px controls,
  reduced motion). No axe exclusions added for 07C. Clean clone, gitleaks,
  Docker + API smoke: PASS. Landing page unchanged. ACRS unchanged
  (listing comparison). /design-system returns 404 with APP_ENV=production.
```


**Implementation (07B):**

```text
Field foundation: FieldLabel (* + programmatic required), FieldDescription,
  FieldErrorMessage (icon + text), FieldSuccessMessage (opt-in), shared
  control classes, Form (native validation, validationErrors for server
  errors), shared popover/option list
Components: Input, Textarea (character count), Checkbox (CheckboxField +
  CheckboxButton, indeterminate), Select, Combobox (contains or manual/async,
  loading status inside the popover), DatePicker (ISO API, en-IN DD/MM/YYYY,
  Monday-first product default + firstDayOfWeek override, min/max/
  unavailable), FileUpload (UX-only validation, deny list, no previews/object
  URLs/transport)
Showcase: form sections + Student enquiry form (simulated server errors)
No new dependencies, no new tokens, no jsdom polyfills (probe: not needed)
Docs: components.md contracts (3B), INC-20 updated, INC-22, INC-23
```

**Verification (07B):**

```text
pnpm check: PASS (frontend 396 tests, backend 139). Headless Chromium on
  the production image: 129/129 (07A suite + popovers axe in Light/Dark at
  390/1024, viewport containment, DatePicker typing/calendar/ISO/Monday
  default/Sunday override, FileUpload rejections and no object URLs, form
  first-invalid focus and server error mapping, 44px mobile controls,
  reduced motion). Clean clone, gitleaks, Docker + API smoke: PASS.
Landing page unchanged. ACRS unchanged (listing comparison).
```

**Implementation (07A):**

```text
Dependencies: react-aria-components 1.21.1, @internationalized/date 3.12.4,
  lucide-react 1.47.0; dev @testing-library/user-event 14.6.7, axe-core 4.13.0
Infrastructure: lib/cx.ts (cx, focusRing), icons/ (curated Lucide set),
  testing/axe.ts, tokens/components.css (control heights 32/40/44 with 44 px
  medium below tablet, focus ring, z-index); semantic surface-hover,
  surface-selected, brand-primary-hover, success-strong, error-strong,
  overlay-scrim (+ derived seaglass-950/400); guard extensions
Components: Button, IconButton, Card, Badge, Tabs, KPI, Timeline, Alert,
  Skeleton (+ LoadingRegion), EmptyState, ErrorState
Showcase: /design-system (development/test only, 404 otherwise, noindex)
Docs: components.md (contracts), ADR-0008, INC-18..INC-21
```

**Verification (07A):**

```text
pnpm check: PASS (frontend 305 tests incl. axe on every component, token
  contrast matrix with new tokens, guards with detector fixtures, showcase
  gate matrix; backend 139). Guard negative check: planted arbitrary value,
  lucide/React Aria imports and raw HTML all fail.
Headless Chromium 1.63 on the production image (APP_ENV=test): 70/70 -
  Light and Dark at 390/768/1024/1440 with axe (WCAG 2.2 AA incl. contrast)
  0 violations, no overflow, no console warnings, no external requests;
  keyboard activation, focus ring in the token colour, tabs keyboard model,
  pending/disabled, 44 px controls on mobile, reduced motion, neutral page
  regression; APP_ENV=production: /design-system 404.
Clean clone, gitleaks, Docker build + API smoke: PASS. Landing page
  unchanged. ACRS unchanged (listing comparison).
```

---

### T00-08 — Application Shell

**Status:** `COMPLETED` (reviewed; merged to `main` via PR #10 with a merge commit, `4a47f98`, 2026-09-28)

**Implementation:**

```text
Shell (frontend/src/shells/, contracts: docs/architecture/application-shell.md):
  ApplicationShell, AppHeader, AppSidebar (collapsible rail / fixed),
  AppNavigation (configuration-driven, nested, badges, aria-current),
  MobileNavigation (T00-07C Drawer), Breadcrumbs, PageHeader, PageContainer /
  PageContent, SkipNavigation, UserMenu (DropdownMenu; Preferences opens the
  existing ThemeSelector), NotificationCenter (Popover; static data),
  CommandSearch (Dialog + Search; Ctrl+K; pages of the current experience),
  global ToastRegion mount, ShellLoading / ShellError, PublicSiteShell,
  ExperienceFrame; NavigationProvider (design-system/components/Router)
  connects React Aria links to the Next.js router
Experience framework: EXPERIENCE ids, typed configuration, registry, page
  resolution and static params (structural only: no auth, authorization or
  tenant resolution; no tenant identifier in routes)
Routes: /platform (7), /app (76), /student (10), /site (5) placeholder pages
  with layout (noindex), loading and error boundaries; other paths 404
"/" unchanged (neutral page; marketing site not integrated, INC-26);
  /design-system gate unchanged (404 in production)
No new dependencies, no new tokens, no theme-runtime or 07A/B/C API changes;
  icon module extended with shell/navigation icons
Docs: application-shell.md; INC-26, INC-27, INC-28
```

**Verification:**

```text
pnpm check: PASS (frontend 555 tests, backend 139). Headless Chromium on the
production image (APP_ENV=test and production): 394/394 — every experience in
Light and Dark at 390/768/1024/1440 (HTTP 200, one main/h1, noindex, no
overflow, axe 0 incl. contrast, no console/hydration errors, no external
requests); skip link, rail/collapse, drawer focus and Escape, menus, Preferences
theme switch + persistence, System theme, notifications, Ctrl+K search, toast,
public-site navigation, client-side links, reduced motion; / neutral page; /design-system 200 in
test and 404 in production; unknown paths 404.
```

---

### T00-09 — Responsive Foundation

**Status:** `COMPLETED` (reviewed; merged to `main` via PR #11 with a merge commit, `265a06d`)

**Implementation:**

```text
Layout primitives (frontend/src/design-system/layout/, "@/design-system/layout";
  conventions: docs/architecture/layout.md):
  responsive.ts (breakpoint vocabulary on the approved tiers, Responsive<T>,
  4px spacing scale 2xs..2xl with section gaps growing from tablet, literal
  column/span class maps), Container (narrow 48rem / standard 72rem / wide
  80rem / full; page gutter 16/24/32px), Stack, Inline (wrap or stackBelow),
  Grid / GridItem (1-6, 12 columns; spans), Section, SplitLayout (1:1, 2:1,
  3:1; DOM order = stacked order), ActionBar (primary on top on mobile,
  wrapping row from tablet), Show (CSS-only responsive visibility)
Shell integration (public APIs unchanged): PageContainer uses the shared
  widths/gutter (+ additive "narrow"); PageContent sections 24 -> 32px;
  PageHeader and Section actions via ActionBar - beside the title while it
  keeps >= 24rem, wrapped below otherwise (fixes a squeezed title at 768/1024)
Defects found in Chromium, fixed without API changes: Kpi long values spilled
  out of narrow cards (wrap-anywhere); ErrorState actions did not wrap;
  DataTable scroll-region focus ring clipped by its frame (new insetFocusRing)
Page conventions: page header/actions, dashboard, data list (FilterBar +
  DataTable), detail (SplitLayout), form (1 -> 2 columns + ActionBar),
  content widths, overflow/long content, RTL readiness
Showcase: layout sections on /design-system; /design-system/layout = generic
  page inside the real shell (development/test only, 404 in production)
No new dependencies, breakpoints or tokens; responsive typography unchanged
  (page title 24 -> 32px already per DESIGN-SYSTEM.md §19). INC-29
```

**Verification:**

```text
pnpm check: PASS (frontend 609 tests, backend 139). Headless Chromium on the
production image (APP_ENV=test and production): 675/675 - the full T00-08
shell regression plus /design-system and /design-system/layout in Light and
Dark at 390/640/768/1024/1280/1440 (no page overflow, no element spilling its
box, axe 0 incl. contrast with no exclusions, no console/hydration errors, no
external requests), breakpoint edges 767/768, 1023/1024, 1439/1440, layout
geometry per width, 44px targets, FilterBar drawer, table scroll region,
keyboard order and unclipped focus ring, reduced motion, System theme,
element-level spill on every experience; /design-system/layout 404 in
production. gitleaks (full history): no leaks. API image smoke: PASS.
Compose config: valid.
```

---

### T00-10 — Accessibility Foundation

**Status:** `COMPLETED` (reviewed; merged to `main` via PR #12, `94cb752`). INC-24 was resolved by T00-10A.

**Implementation:**

```text
Contract: docs/architecture/accessibility.md (WCAG 2.2 AA; keyboard, focus,
  names, forms, live regions, overlays, tables, motion, contrast, landmarks,
  headings, links vs buttons, touch targets, testing, screen checklist,
  known exceptions)
Foundation: app/globals.css :focus-visible token fallback + reduced-motion
  safety net; design-system/testing/a11y.ts (expectNamedControls,
  tabSequence, expectFocusContained, expectFocusRing, expectHeadingOutline);
  guards: outline-none only with a replacement or "a11y-focus:"
  justification, every transition/animation paired with a reduced-motion
  variant, no positive tabIndex
Verified defects fixed (public APIs unchanged): Pagination focus lost to
  <body> at first/last page; Tabs focus ring clipped by the scrolling list
  (insetFocusRing); Popover Dismiss buttons outside the dialog (axe region)
  and focus not contained (popover is now the dialog); FileUpload drop zone
  named "DropZone"; DataTable/Search status regions mounted with their text
  (now persistent; DataTable announces error/empty); Toast region not
  reachable with F6 (landmark never registered); Breadcrumb links 24px on
  mobile (now 44px)
Tests: cross-component contract (components/accessibility.test.tsx), shell
  accessibility for all experiences (ShellAccessibility.test.tsx), page-level
  names and heading outline, brand-primary non-text contrast, INC-24 pairs
  pinned
No new dependencies, tokens, breakpoints or ADRs; no backend/infra changes
Remaining exceptions: Combobox axe rules while open (React Aria, documented,
  no repository exclusion); INC-24 Dark state text on elevated surfaces
  (token decision needed); 32px sm/in-field controls (>= 24px, WCAG 2.5.8)
```

**Verification:**

```text
pnpm check: PASS (frontend 684 tests, backend 139). Headless Chromium on the
production image (APP_ENV=test and production): 1386/1386 - the full T00-08
and T00-09 suites plus: keyboard walk of every focus stop on all experiences,
/design-system and /design-system/layout in Light and Dark at
390/768/1024/1440 (visible token ring, ring contrast >= 3:1, never clipped,
never in hidden content, 44px mobile targets, axe 0 incl. contrast, no console
errors); overlay matrix (Dialog, AlertDialog x2, Drawers, Popovers, menus:
focus entry, name, axe while open, containment, Home/End, Escape, focus
return) at 390/1024 in both themes; context menu, Select, calendar, time
segments; Combobox exception limited to its 4 documented rules while open and
axe 0 once closed; Pagination focus; Tabs keyboard and inset ring; form
first-invalid focus + error association; toast region F6 and keyboard
dismissal; reduced motion; System theme; /design-system and
/design-system/layout 404 in production. gitleaks (full history): no leaks.
API image smoke: PASS. Compose config: valid.
```

---

### T00-10A — Accessibility Token Correction (INC-24)

**Status:** `COMPLETED` (reviewed; merged to `main` via PR #13, `9f00b2e`)

**Implementation:**

```text
Measured: Dark *-text (= *-400) on surface-elevated/surface-hover: error
  3.79, info 4.03, success 4.19, warning 4.22; on surface-selected 4.00-4.45
Tokens (approved narrow exception): 4 derived primitives, documented mix
  formula, no palette change: success-300 #6DB096 mix(success-600, ice-100,
  0.62), warning-300 #C59B5B (0.72), error-300 #D59293 (0.56), info-300
  #79AAC8 (0.58); Dark success/warning/error/info-text -> *-300 (Dark block
  + no-JS fallback). Unchanged: every existing primitive, Light mappings,
  Dark indicators and success/error-strong fills (*-400)
Result: Dark *-text on surface-elevated: error 4.72, info 4.74, success
  4.68, warning 4.63; surface-selected 4.89-5.00; other surfaces >= 5.52
Tests: design-system/testing/contrast.ts (shared parsing + expectContrast);
  tokens.test.ts state text x every surface (Light/Dark, no exceptions) +
  mapping pins; components/state-text.test.tsx (rendered pairs: field
  error/success, Switch error, Alert, ErrorState, Toast, destructive menu
  item; Dialog, AlertDialog, Drawer, Popover; Light/Dark; axe)
Showcase (development/test only): "Validation in overlays" fixture
No new dependencies, component APIs, layouts, breakpoints or ADRs; no
  backend/infra changes
```

**Verification:**

```text
pnpm check: PASS (frontend 783 tests, backend 139). Headless Chromium on the
production image (APP_ENV=test and production): 1722/1722 - the full T00-08,
T00-09 and T00-10 suites plus 336 T00-10A checks: state text inside the
validation Dialog, Drawer and Popover in Light, Dark, System (OS dark) and
System (OS light) at 390/768/1024/1440 (computed colour vs effective
background >= 4.5:1; measured Dark minimum error-text 4.72, success-text
4.68 on surface-elevated, info/warning-text 5.57/5.55 on their surfaces;
axe 0 incl. color-contrast, no overflow, Escape + focus return). Combobox
exception unchanged. gitleaks (full history): no leaks. API image smoke:
PASS. Compose config: valid.
```

---

# 9. PHASE 01 — AUTHENTICATION & MULTI-TENANCY

## Phase Status

```text
COMPLETED (per L1, 2026-10-08; D18 Chromium journeys deferred, T01-10)
```

## Phase Completion

```text
10 / 11 tasks COMPLETED (T01-00 … T01-09); T01-10 READY_WITH_D18_DEFERRED
(gate passed locally, merged by PR #31; D18 not run)
```

Re-sequenced by T01-00 (decision D1; the mapping from the previous IDs is in TASKS.md, Phase 01).

| Task | Description | Status |
|---|---|---|
| T01-00 | Architecture Review | `COMPLETED` (approved 2026-09-30) |
| T01-01 | Backend, Database & API Foundation | `COMPLETED` (PR #14, `42bc8b1`) |
| T01-02 | Audit Foundation | `COMPLETED` (PR #16, `91d0180`) |
| T01-03 | Tenancy Core | `COMPLETED` (PR #19, `f602631`) |
| T01-04 | Tenant Identity & Authentication | `COMPLETED` (PR #20, `daa6526`) |
| T01-05 | Authorization & RBAC | `COMPLETED` (PR #21, `ee956e5`) |
| T01-06 | Platform Identity & MFA | `COMPLETED` (PR #25, `9fdb40a`) |
| T01-07 | Platform Administration Foundation (API) | `COMPLETED` (PR #27, `fe0b019`) |
| T01-08 | Tenant Administration Foundation (API) | `COMPLETED` (PR #29, `fd70d7d`) |
| T01-09 | Frontend Authentication & Session Integration | `COMPLETED` — T01-09A (tenant) PR #30 (`2af531b`); T01-09B (platform/MFA UX, `5190a7b`) and T01-09C (tenant MFA UX, `77773dd`) PR #31 (`9009db5`). D18 Chromium journeys not run (deferred, T01-10); no CI result recorded for PR #31 |
| T01-10 | Security Verification Gate | `READY_WITH_D18_DEFERRED` (local gate 2026-10-07; merged by PR #31, `9009db5`; D18 not run). The label is not in the §4 status list (open tracker item, requirements-traceability.md) |

### T01-01 — Backend, Database & API Foundation

**Status:** `COMPLETED` (merged to `main` by PR #14, merge commit `42bc8b1`; CI verified)

**Implementation:**

```text
Dependencies (D4): sqlalchemy[asyncio] 2.0.54, asyncpg 0.31.0, alembic 1.20.0;
  dev import-linter 2.15 (Python 3.14 wheels, 7-day cooldown)
Database: UUIDv7 ids; Base + naming convention; UUIDPrimaryKey, Timestamp
  (timestamptz), Versioned (optimistic lock -> 409) mixins; app-role engine;
  DbSession = one transaction per request, SET LOCAL app.realm/request_id/
  tenant_id/user_id, committed BEFORE the response (scope=function), rolled
  back on error
Migrations: Alembic (owner role, model discovery, runtime role names for
  grants); baseline 0001 revokes runtime write access to alembic_version;
  pnpm db:migrate / db:check; compose "migrate" one-shot (only service with
  owner credentials); database/init/02-test-database.sh (mti360_test)
API: RequestContext; realm routers /api/v1/platform, /api/v1, /student,
  /public, /webhooks with guards run first; deny by default (401) until
  T01-04/T01-06; envelope {data, meta} / {error: {code, message, details,
  request_id}}; RequestModel extra=forbid; offset pagination + allow-listed
  sort; operationId <realm>_<tag>_<function>
Operations: JSON logs with redaction, request_id, no query strings; uvicorn
  access log off; X-Request-ID; no-store + nosniff on /api
Architecture: import-linter layers main -> api -> modules -> integrations
  -> core; ADR-0010 (sessions, identity/credential split - D14 amended),
  ADR-0011 (RBAC), ADR-0012 (encryption); backend-foundation.md incl.
  post-commit side-effect semantics (D10 amended)
No authentication, tenant, user or business tables; no frontend changes
```

**Verification:**

```text
Backend 219 tests (was 139): unit, API conventions, security (realm guards,
route-coverage meta-test over effective routes) and 11 PostgreSQL
integration tests (migrations up/down/check, role privileges, commit/
rollback, commit-before-response, SET LOCAL isolation, mixins). Without the
TEST_*_DATABASE_URL variables: 208 passed, 11 skipped. ruff, ruff format,
mypy (strict), import-linter: pass. Mutation checks: the default FastAPI
dependency scope fails the commit-ordering test; a core -> api import breaks
the layer contract. actionlint: pass. See the development log for the full
gate list.
```

### T01-02 — Audit Foundation

**Status:** `COMPLETED` (merged to `main` by PR #16, merge commit `91d0180`)

**Implementation:**

```text
Database: migration 0002 audit_events (UUIDv7 id, request_id, realm,
  tenant_id NULL without FK, principal_id, category security|admin|
  data_access|domain, event_type, target_type/target_id, JSONB metadata,
  created_at); check constraints; 3 indexes; mti_app SELECT/INSERT only,
  mti_readonly none; triggers reject UPDATE/DELETE/TRUNCATE for every role;
  first RLS policies (platform reads all, tenant reads own tenant, INSERT
  bound to trusted tenant and realm); mti_app stays NOBYPASSRLS
Code: app/core/audit (events, metadata, models, writer, security);
  write_audit_event in the request transaction; record_security_event
  buffers per request, the realm guard (function-scoped yield dependency)
  flushes after DbSession has released its connection and before the
  response, via context_transaction (core/db/session.py); flush failure
  logged (request ID, realm, count, exception class) and swallowed
Docs: ADR-0013, backend-foundation.md §12, security.md §11, tenancy.md,
  INC-35
No authentication, tenants, users, producers, outbox, queue or retry
```

**Verification:**

```text
Backend 307 tests (was 222): 49 PostgreSQL integration tests (was 11) run
with REQUIRE_DATABASE_TESTS=1 - schema, constraints, privileges,
append-only (app role and owner), RLS read/insert matrix, migration
down/up without orphans, writer commit/rollback/failure, security-event
flush on a one-connection pool, flush failure logging. Without the
database variables: 258 passed, 49 skipped. ruff, ruff format, mypy
(strict), import-linter (2 kept): pass. Negative control: a request-scoped
DbSession makes the flush time out on the one-connection pool and fails the
lifecycle tests.
```

### T01-03 — Tenancy Core

**Status:** `COMPLETED` (merged to `main` by PR #19, merge commit `f602631`)

**Implementation:**

```text
Database: migration 0003 - tenants (UUIDv7 id, name, status CHECK on the 8
  lifecycle states, timestamps, version) and campuses (TenantScopedMixin,
  name, required upper-case code unique per tenant, UNIQUE (tenant_id, id),
  FK to tenants ON DELETE RESTRICT); mti_app SELECT/INSERT/UPDATE (no
  DELETE), mti_readonly SELECT; RLS enabled (not forced): campuses
  realm-agnostic tenant_id = app.tenant_id (ALL, USING + WITH CHECK),
  tenants realm-aware (platform/system read all and write, any other
  context reads its own row only); roles unchanged, NOBYPASSRLS
Code: app/core/tenancy - TenantScopedMixin, tenant_foreign_key(), ORM
  filter (do_orm_execute + with_loader_criteria, include_aliases; SELECT,
  UPDATE, DELETE; fails closed), TenantScopedRepository (select/find/get/
  list/count/add, no delete, cross-tenant = 404), system_context (SYSTEM
  realm, refused inside HTTP); context_transaction records the context in
  session.info; context_scope() binds a context outside HTTP.
  app/modules/tenants - Tenant model, TenantStatus, suspend/reactivate,
  status access policy; app/modules/institute - Campus model
Docs: ADR-0014; backend-foundation §13; tenancy, security §1a,
  repository-structure; INC-36 … INC-41 (INC-32 updated); script.py.mako
No API, authentication, users, memberships, provisioning, audit producers,
  frontend or dependency changes
```

**Verification:**

```text
Backend 410 tests (was 307): 99 PostgreSQL integration tests (was 49) with
REQUIRE_DATABASE_TESTS=1; without the database variables 311 passed, 99
skipped. New: tenancy schema/migration (17), isolation (33), unit (53).
ruff, ruff format, mypy (strict), import-linter (2 kept): pass. pnpm check
(frontend 783 tests and build included): pass. API image build + docker
smoke test: pass. Negative control: with the ORM filter disabled, 9 tests
fail (owner-role ORM isolation, bulk UPDATE/DELETE, fail-closed). CI not
run (not pushed).
```

### T01-04 — Tenant Identity & Authentication

**Status:** `COMPLETED` (merged to `main` by PR #20, merge commit `daa6526`)

**Implementation:**

```text
Database: migration 0004 - users, user_credentials, tenant_memberships,
  membership_campuses, user_sessions, password_reset_tokens,
  user_invitations; composite FKs (membership campus in the membership's
  tenant; session tenant among the user's memberships; session campus in
  the session tenant); mti_app SELECT/INSERT/UPDATE (no DELETE), no access
  for mti_readonly; RLS on every table (21 policies incl. tenants_member_
  read), pre-authentication lookup keys app.auth_email / app.auth_token_hash
  / app.session_token_hash matched by equality; no SECURITY DEFINER
Code: app/modules/identity (domain, tokens, passwords, lookup, models,
  repository, service, schemas, router, events, templates); core/ratelimit
  (Redis, auth: namespace, fail closed), core/net (TRUSTED_PROXY_HOPS),
  integrations/email (SMTP + fake); realm guard resolves sessions
  (Access.AUTHENTICATED / SESSION / ANONYMOUS), CSRF token and same-origin
  checks; errors SESSION_REFRESH_REQUIRED, SERVICE_UNAVAILABLE, Retry-After;
  settings APP_BASE_URL, TRUSTED_PROXY_HOPS, ARGON2_*, SMTP_TIMEOUT_SECONDS;
  middleware clears the request context after the request
Dependencies: argon2-cffi 25.1.0 (bindings 26.1.0), redis 8.1.0 (7-day
  cooldown respected); blocklist SecLists 10k (MIT, pinned commit)
Infra: compose api REDIS_URL + Mailpit; CI starts Redis (TEST_REDIS_URL)
Docs: ADR-0015, identity-authentication.md, backend-foundation §14,
  security, tenancy, environments, repository-structure, runbook,
  INC-42/INC-43
No frontend, RBAC, platform identity, MFA, provisioning or administration
```

**Verification:**

```text
Backend 538 tests (was 410): 170 PostgreSQL/Redis integration tests (was 99)
with REQUIRE_DATABASE_TESTS=1; without the database and Redis variables
368 passed, 170 skipped. New: identity schema/RLS 13, authentication API
23, session/recovery API 32, rate limiting 4, identity rules 40, email 5,
security boundaries 4, settings 6, API conventions 1. ruff, ruff format,
mypy (strict), import-linter (2 kept): pass. pnpm check (frontend 783 tests
and build included): pass. API image build + docker smoke test: pass.
Compose config: valid. gitleaks (full history + tree): no leaks. Negative
control: with the CSRF/same-origin gate disabled, 5 tests fail. CI not run
(not pushed).
```

### T01-05 — Authorization & RBAC

**Status:** `COMPLETED` (PR #21, merge commit `ee956e5`)

**Implementation:**

```text
Database: migration 0005 - permissions (catalogue: 15 tenant + 10 platform
  permissions; SELECT only at runtime, also mti_readonly), roles,
  role_permissions (generated permission_realm = 'tenant' in the FK to the
  catalogue), membership_roles; composite tenant FKs; RLS (10 policies +
  permissions_read); triggers roles_protect_system and
  role_permissions_protect_system (SECURITY INVOKER) keep system roles
  immutable for every role incl. the owner (D-B2); INSTITUTE_OWNER and ADMIN
  cloned for existing tenants; no assignments
Code: app/core/authz (registry, authorize, require_permission,
  authz.denied); RequestContext permissions / all_campuses / campus_ids;
  modules' permissions.py (institute, identity, access, tenants, audit,
  platform_identity); app/modules/access (models, catalog, templates,
  repository, service, events); platform_identity/roles.py (platform role
  map); identity session resolution computes effective permissions (union,
  D-B1 filter); session permissions + roles; app/api/coverage.py (reviewed
  exemptions public_route / authenticated_only)
Docs: ADR-0016, authorization.md, security §5, tenancy §3/§4,
  backend-foundation §15, repository-structure, docs index
Deferred: platform_user_roles (T01-06), role administration API (T01-08),
  provisioning clone call (T01-07), entitlements (Phase 15), frontend (T01-09)
```

**Verification:**

```text
Backend 644 tests (was 538): 229 PostgreSQL/Redis integration tests (was
170) with REQUIRE_DATABASE_TESTS=1; without the database and Redis variables
415 passed, 229 skipped. New: RBAC schema/RLS 21, permission sync 3, session
permissions 7, authorization API 12, access service 16, registry 23, engine
11, route coverage 10, authorization boundaries 3. ruff, ruff format, mypy
(strict), import-linter (2 kept): pass. pnpm check (frontend 783 tests and
build included): pass. API image build + docker smoke test: pass. Compose
config: valid. gitleaks (full history): no leaks. Negative controls:
without the engine's tenant-scope check 1 test fails; without the
resource-campus check 2 tests fail. CI not run.
```

### T01-06 — Platform Identity & MFA

**Status:** `COMPLETED` (merged to `main` by PR #25, merge commit `9fdb40a`)

**Implementation:**

```text
Database: migration 0006 - platform_users, platform_user_credentials,
  platform_user_roles, platform_sessions, platform_mfa_factors,
  platform_recovery_codes, platform_password_reset_tokens; user_mfa_factors,
  user_recovery_codes, user_sessions.mfa_pending / mfa_failed_attempts; RLS
  on app.realm = 'platform', app.platform_user_id and equality-matched
  lookup keys; nothing for tenant contexts or mti_readonly; no SECURITY
  DEFINER
Code: app/core/security (encryption, totp, mfa); authz step-up (10 min,
  STEP_UP_REQUIRED); app/modules/platform_identity (models, lookup,
  repository, service, router, schemas, events, templates, bootstrap);
  tenant MFA in app/modules/identity; app/cli.py create-platform-admin;
  realm guard Access.MFA_PENDING and the platform session cookie
Docs: ADR-0017, TASKS.md, docs index (the locked decision record
  platform-identity.md is on docs/T01-06-platform-identity-decisions)
Deferred: MFA reset route and platform user management (T01-07), screens
  (T01-09), WebAuthn / SMS / email OTP / trusted devices (D6-4)
```

**Verification:**

```text
Backend 729 tests (was 644): 290 PostgreSQL/Redis integration tests (was
229) with REQUIRE_DATABASE_TESTS=1; without the database and Redis variables
439 passed, 290 skipped. Migration head 0006. ruff, ruff format, mypy
(strict), import-linter (2 kept): pass. pnpm check (frontend 783 tests and
build included): pass. API image build + docker smoke test: pass. Compose
config: valid. gitleaks (full history): no leaks. No frontend changes. CI
not run.
```

### T01-07 — Platform Administration Foundation (API)

**Status:** `COMPLETED` (merged to `main` by PR #27, merge commit `fe0b019`)

**Implementation:**

```text
Database: migration 0007 - platform_user_invitations (RLS), tenants.
  owner_membership_id (composite FK into the tenant), revoke reasons
  tenant_suspended / admin_suspended; 18 existing policies altered in place
  with one equality-matched term each (provisioning, suspension target,
  owner, administration target, invitation token); downgrade restores them
Code: app/modules/tenants (scopes, repository, service, router, schemas,
  events, templates); app/modules/platform_identity (admin,
  admin_repository, admin_router, admin_schemas; lookup administration
  transaction; invitation events and template); app/modules/audit (service,
  router); step-up on platform_user.suspend/reactivate; GUARDIAN_ROLE and
  OWNER_TEMPLATE constants; route-coverage exemptions for the two public
  invitation routes
Docs: ADR-0018, platform-administration.md status, INC-39 decided, TASKS.md,
  docs index
Deferred: screens (Phase 02), provisioning idempotency (T02-12), tenant
  audit read of platform events (T01-08)
```

**Verification:**

```text
Backend 772 tests (was 729): 329 PostgreSQL/Redis integration tests (was
290) with REQUIRE_DATABASE_TESTS=1; without the database and Redis variables
443 passed, 329 skipped. New: administration schema/RLS 8, tenants API 13,
platform users API 15, audit API 3, administration boundaries 4. Migration
head 0007. ruff, ruff format, mypy (strict), import-linter (2 kept): pass.
pnpm check (frontend 783 tests and build included): pass. API image build +
docker smoke test: pass. Compose config: valid. gitleaks (full history): no
leaks. Negative controls: without the suspension key 1 test fails; without
self-protection 2 tests fail. No frontend changes. CI not run.
```

### T01-08 — Tenant Administration Foundation (API)

**Status:** `COMPLETED` (merged to `main` by PR #29, merge commit `fd70d7d`)

**Implementation:**

```text
Database: migration 0008 - users_insert invitee-key term (D8-1),
  audit_events_tenant_read limited to tenant-realm events (D8-2),
  membership_campuses.removed_at + UPDATE + membership_campuses_update policy
  (campus scope without DELETE, T01-04 D16); downgrade restores the policies
  and deletes removed rows first
Code: app/modules/identity (members, members_repository, members_router,
  members_schemas; membership transitions; member events; invitation email);
  app/modules/access (refuse_self, keep_an_owner with a per-tenant advisory
  lock, protected remove_role, roles API and permission catalogue);
  app/modules/institute (campuses, institute summary); tenant audit read in
  app/modules/audit; app/seed.py + `python -m app.cli seed` +
  database/seeds/dev.json
Docs: ADR-0019, tenant-administration.md status, TASKS.md, docs index,
  database/README.md
Deferred: screens (Phase 03), campus status and archival (INC-40), institute
  profile and branding (Phase 03, INC-34)
```

**Verification:**

```text
Backend 816 tests (was 772): 363 PostgreSQL/Redis integration tests (was
329) with REQUIRE_DATABASE_TESTS=1; without the database and Redis variables
453 passed, 363 skipped. New: members API 19, roles/campuses/institute API 7,
tenant audit API 3, tenant administration schema/RLS 4, development seed 1
(+ 7 unit), tenant administration boundaries 3. Migration head 0008 (round
trip tested). ruff, ruff format, mypy (strict), import-linter (2 kept): pass.
Negative controls: without self-protection or the last-owner count, 3 member
tests fail. No frontend changes (frontend checks not run). CI not run.
```

### T01-09A — Frontend Tenant Authentication & Session

**Status:** `COMPLETED` (implementation commit `a4a3cfe`; merged to `main` by PR #30, merge commit `2af531b`). T01-09B (platform and MFA UX) followed once its UX contract was frozen (B1 resolved, see below).

**Implementation:**

```text
Proxy: app/api/[...path]/route.ts + lib/api/proxy.ts - /api/v1/* to the
  server-only API_BASE_URL; request allow-list Cookie (session cookies only),
  X-CSRF-Token, Origin, Sec-Fetch-Site, Content-Type, Accept, User-Agent and
  X-Forwarded-For rebuilt with ONE entry (the browser address, trusting the
  frontend's server-only TRUSTED_PROXY_HOPS proxies in front of Next.js,
  default 0; the API then uses TRUSTED_PROXY_HOPS=1); response allow-list
  Set-Cookie (all), X-Request-ID, Retry-After, Content-Type, Cache-Control
  (no-store default); status and envelope unchanged; only upstream failures
  are logged (method + path), never bodies, queries, cookies or headers
API and session: lib/api (typed contracts, ApiError without the server
  message, NetworkError, SessionRefreshedError, browser client);
  lib/session (server read of GET /session with React cache and the /app
  gate; client provider with the T01-05 §11 matrix: 401 re-read and routing,
  SESSION_REFRESH_REQUIRED GET retried once / unsafe never resent,
  PERMISSION_DENIED background re-read; visibility re-read, SessionSync on
  every page navigation; `next` allow-list; fragment tokens; sign-out)
Authorization UX: lib/authz (requirement map on the tenant navigation,
  can/canAny/canAll, meets, filterNavigation, PermissionGate, RESOURCE-01
  feedback with 5 s deduplication); AUTHZ-01 and RESOURCE-02 in-shell views
  (shells/AccessStates.tsx, app/app/not-found.tsx); DASH-01 empty dashboard
Screens: (tenant-auth) /login (+ tenant MFA verify/recovery step),
  /forgot-password, /reset-password#token=, /accept-invitation#token=,
  /select-institute, /select-campus, /session-ended; features/identity
Shell: /app layout and page guarded server-side; TenantContext,
  CampusSwitcher, session UserMenu (SESSION-01 header, sign-out), mobile
  Institute/Campus menu items, other-tab notice (app/app/tenant-frame.tsx)
Design system: AuthenticationTemplate (T16), Input isRevealable and
  autoCapitalize, HideIcon, MailIcon, h1 + titleRef on ErrorState/EmptyState,
  h1 on CardHeader, DropdownMenu header, RadioGroup isLabelHidden
src/proxy.ts: /app/* without the session cookie -> /session-ended (cookie
  presence only, UX); UNRELEASED pages visible in development only
Not built: T01-09B (then blocked on B1; since implemented, below); the unsaved-changes guard before switching
  (T01-04 §8.8 makes it conditional on "a future form-level hook"); security
  headers / CSP in src/proxy.ts (not T01-09); TanStack Query / Zod (not
  installed; not needed for this slice)
```

**Verification:**

```text
Frontend 1058 tests in 79 files (was 783 in 60): proxy forwarding and
stripping, X-Forwarded-For, Set-Cookie / X-Request-ID / Retry-After, log
content; client envelope and errors; `next` open-redirect matrix; server
session gate; provider error matrix incl. suspended / revoked membership,
no-institute and campus-required routing; requirement map, navigation
filtering, PermissionGate, no authority from storage or URL, no role gating
(static); AUTH-01 identical DOM for every refused sign-in, MFA verify /
recovery / invalid / ended; reset and invitation fragment handling; choosers;
in-shell controls; AUTHZ-01 / RESOURCE-02; telemetry (no secret in console,
storage, URLs or the page); axe (jsdom, Light and Dark data-theme).
prettier, eslint (0 warnings), tsc, next build: pass; no server value in the
browser bundles. Backend unchanged: ruff, ruff format, mypy, import-linter,
uv lock --check pass; backend pytest not run (no backend change).
Not run: D18 Chromium journeys J1-J10 and pixel checks at 390/768/1024/1440
(the harness needs containers and servers, excluded by this task's runtime
rules); CI not run.
```

### T01-09B — Platform Identity & MFA UX

**Status:** `READY_FOR_REVIEW` (implemented and verified on `feat/T01-09B-platform-identity-mfa-ux`; one implementation commit; not pushed, not merged). Blocker **B1 is resolved** by the frozen contract `docs/ui/T01-09B-PLATFORM-IDENTITY-MFA-UI.md` (readiness review 2026-10-07, `READY_FOR_IMPLEMENTATION`; decisions D9B-1 … D9B-12). **D9B-8 accepted** (partial PLAT-52). **D9B-9 accepted** (tenant MFA enrolment/removal deferred to **T01-09C**).

> **Update 2026-10-28 (R0 tracker correction):** `COMPLETED`. Merged to `main` by PR #31 (merge commit `9009db5`, 2026-10-07), together with T01-09C and the T01-10 commits. No CI result for PR #31 is recorded. The D18 Chromium journeys were not run (deferred, T01-10).

**Implementation:**

```text
Routes: app/platform split into route groups — (auth): /platform/login,
  /forgot-password, /reset-password#token=, /accept-invitation#token=,
  /session-ended (T16, no shell); (console): /platform, /platform/profile
  and the T00-08 placeholders, guarded by the server page gate
Screens: PLAT-01 sign-in; PLAT-02 verify / recovery code (the T01-09A
  MfaStep, generalised by realm — one implementation); PAUTH-04 set-up
  (explicit start, setup key + otpauth link + Copy key, no QR); PAUTH-05
  recovery codes (once, Copy codes, required acknowledgement,
  beforeunload guard); PAUTH-01/02/06 (the T01-09A screens with
  realm="platform"); PAUTH-03 invitation (masked email, password only);
  PAUTH-07 step-up Dialog; partial PLAT-52 Sign-in security
  (identity, MFA status, codes remaining, Generate new recovery codes)
Session: lib/session platform-routes (platform next / reason allow-lists),
  platform-server (GET /api/v1/platform/session with ONLY the platform
  cookie; pending = 401 = no session), platform-client, platform-session,
  PlatformSessionProvider (T01-05 §11 matrix on /api/v1/platform/*;
  STEP_UP_REQUIRED → PAUTH-07 → exactly one resend; cancel → nothing;
  visibility re-read; no polling, no idle timer). MFA-pending status and
  CSRF token in memory only; a reload restarts sign-in (D9B-2)
Proxy: lib/api forwards only the called realm's session cookie
  (/api/v1/platform/* → __Host-mti360_psid, else __Host-mti360_tsid;
  D9B-10); src/proxy.ts also redirects protected /platform paths without the
  platform cookie to /platform/session-ended (UX only)
Shell: platform-frame — permission-filtered navigation (Overview ALWAYS,
  Tenants tenant.read, Platform Users platform_user.read, Audit audit.read,
  System Health / Integrations / Settings UNRELEASED), account menu (name,
  email, role labels display-only; Sign-in security, Preferences, Sign
  out), platform sign-out, zero-permission Overview state, low
  recovery-codes warning (<= 3, server session)
Design system: AuthenticationTemplate context label + titleRef; CardHeader
  titleRef; CopyButton; SecretValue / CodeList (font-mono, no new token);
  MfaCodeField; UserMenu hideUnavailable; ShellAccessDenied / ShellNotFound
  copy props (tenant defaults unchanged)
Not built (out of scope): tenant MFA (T01-09C); QR codes; download/print;
  idle warning; signed-in password change; self-service MFA removal or
  re-enrolment; session lists; platform administration screens (Phase 02)
```

**Verification:**

```text
Frontend 1216 tests in 87 files (was 1058 in 79): proxy cookie realm
isolation; src/proxy.ts platform redirects and public auth routes; platform
next/reason allow-lists (open redirects, auth routes as destinations, /app
rejected, tenant next rejects /platform); server gate (no cookie, valid,
invalid/401, tenant cookie only, pending, read error); provider matrix (401,
SESSION_REFRESH_REQUIRED GET once / POST never, PERMISSION_DENIED,
visibility, no polling); step-up (exactly one resend, cancel, Escape,
repeated STEP_UP_REQUIRED, 401, 422, 429, refresh in dialog, no resend after
5xx/network); PLAT-01 identical DOM for every refusal; PLAT-02; PAUTH-04
(no start on mount, one start under StrictMode, restart, 422 keeps key, key
dropped after confirmation); PAUTH-05 (acknowledgement, beforeunload);
PAUTH-01/02/03/06; console (page gate, navigation by permission never role
name, zero permission, account menu, sign-out never touches the tenant
session, PLAT-52 regeneration with step-up); security flows (no password,
token, MFA/recovery code, secret, otpauth URI or CSRF token in console,
storage, URLs, title or page; fragments removed; no storage authority);
axe in Light and Dark. prettier, eslint (0 warnings), tsc, next build: pass;
no server value or cookie name in the browser bundles. No backend change.
The showcase whole-page test budget was raised from 20 s to 40 s (it timed
out at ~24 s under the heavier full-suite load; ~2 s alone).
Not run: D18 Chromium journeys and pixel checks at 390/768/1024/1440
(the external harness needs containers and servers, excluded by the runtime
rules); CI not run.
```

### T01-09C — Tenant MFA UX

**Status:** `READY_FOR_REVIEW` (implemented and verified on `feat/T01-09B-platform-identity-mfa-ux` as a second local commit after T01-09B `5190a7b`; not pushed, not merged). Completes **D9B-9**. Contract `docs/ui/T01-09C-TENANT-MFA-UI.md` (D9C-1 … D9C-6).

> **Update 2026-10-28 (R0 tracker correction):** `COMPLETED`. Merged to `main` by PR #31 (merge commit `9009db5`, 2026-10-07). No CI result for PR #31 is recorded. The D18 Chromium journeys were not run (deferred, T01-10).

**Implementation:**

```text
Route: /app/account/security — AUTH-04 Sign-in security (personal; any
  ready tenant session; server gate requireReadyTenantSession), reached from
  the account menu item "Sign-in security" (D9C-1); no navigation item, no
  new permission
Feature: features/identity/TenantSignInSecurity — Account (read-only) and
  Two-step verification: set-up on an explicit press (POST
  /session/mfa/enrolment), key Dialog (shared AuthenticatorSetupSteps: key,
  Copy key, otpauth link, settings; no QR) with the confirm code (POST
  /session/mfa/enrolment/confirm), recovery codes once in a non-dismissable
  Dialog (shared RecoveryCodesPanel, required acknowledgement, beforeunload
  guard), turning off with a current code (POST /session/mfa/remove); every
  call through TenantSessionProvider.request (tenant cookie, CSRF, T01-05
  matrix); the session is re-read after each change (D9C-4)
Shared: RecoveryCodesPanel moved to features/identity with a per-realm
  hint; AuthenticatorSetupSteps extracted from the platform EnrolmentStep
  (platform behaviour unchanged); client Session gains mfaEnabled (display
  only); tenant account menu gains "Sign-in security"
Sign-in step: unchanged (T01-09A MfaStep, shared with PLAT-02)
Backend limitations kept: no tenant recovery-code count or regeneration
  (BG-T1), no tenant step-up (BG-T2), no institute MFA policy (BG-T3)
```

**Verification:**

```text
Frontend 1243 tests in 90 files (was 1216 in 87): Sign-in security status,
set-up (no start on mount under StrictMode, one start on press with the
tenant CSRF token on tenant paths, key/link/settings, no QR, copy on press,
wrong code keeps the key, success drops the key, codes once, Escape does not
dismiss, acknowledgement, beforeunload, session re-read, focused outcome,
cancel, 409, SESSION_REFRESH_REQUIRED not resent, PERMISSION_DENIED, 401,
429), turning off (wrong code, success, cancel), page gate and account menu,
source rules (no role gating, storage, logging or platform paths), tenant
sign-in step (rotated-session destination, tenant paths only, refused
recovery code, 429, focus), leak checks across complete flows; axe in Light
and Dark. All T01-09A and T01-09B tests unchanged and passing. prettier,
eslint (0 warnings), tsc, next build: pass; no server value or cookie name
in the browser bundles. No backend change.
Not run: D18 Chromium journeys (environment/runtime limitation); CI not run.
```

### T01-10 — Security Verification Gate & Phase Close-out

**Status:** `READY_WITH_D18_DEFERRED` (gate run locally on 2026-10-07 on `feat/T01-09B-platform-identity-mfa-ux`; not pushed, no PR). The automated and security gates pass. The D18 Chromium journeys were **not run** (environment/runtime limitation), so T01 is not classified `READY_FOR_T01_CLOSE`.

> **Update 2026-10-28 (R0 tracker correction):** the gate's commits (`f55ff50`, `71f3d87`, `32d3eaa`) were merged to `main` by PR #31 (merge commit `9009db5`, 2026-10-07). The status label is unchanged: the D18 Chromium journeys have still not run. `READY_WITH_D18_DEFERRED` is not one of the §4 statuses; this is recorded as an open tracker item in [requirements-traceability.md](docs/architecture/requirements-traceability.md).

**Scope verified:** T01-01 … T01-08 (backend unchanged since `main` `2af531b`) and T01-09A/B/C (frontend).

```text
Realms        platform/tenant guards; realm-scoped cookie forwarding (D9B-10);
              pending MFA sessions are 401 outside the MFA routes
Tenancy       trusted server context only; tenant switch validated against
              memberships (404); campus scope server-side; RLS on every table
RLS / DB      narrow equality-matched keys exactly as D7-1, D7-2, D7-3, D7-8
              and D8-1 lock them; tenant audit read limited to tenant-realm
              events (D8-2); USING (true) only on the global permission
              catalogue; no SECURITY DEFINER, BYPASSRLS or unscoped(); no
              DELETE on identity tables; alembic_version SELECT-only for the
              runtime roles; audit append-only (privileges and triggers);
              migration chain 0001 -> 0008 linear, head 0008
AuthN / MFA   session rotation at login, MFA and institute switch; TOTP replay
              protection; encrypted secrets; HMAC recovery codes; step-up in
              authorize() only
AuthZ         permission codes only (no role-name gating in backend or
              frontend); the bootstrap and last-Super-Admin role queries are
              the documented D6-1 / D7-5 data checks, not authorization
Frontend      the server page gate is authoritative; src/proxy.ts is cookie
              presence only; no secrets in storage, URLs, console or bundles
```

**Findings:**

```text
F-01 HIGH (fixed, f55ff50 + 71f3d87)  CI gitleaks scan flagged 3
     synthetic fixtures (fake setup key and password) in the T01-09B/C
     frontend leak-check tests; the secrets job would fail. Allowlisted by
     exact path AND value with self-test cases; the follow-up adds the
     self-test script (which names the exact values) as a second exact
     path. Full-history scan clean.
F-02 LOW  (documented)      Full frontend suite with Vitest's default worker
     count (32 here) times out a different, unchanged test on each run while
     the Docker runtime shares the host; with --maxWorkers=8: 1243/1243 twice.
     CI (4 vCPU) unaffected. No code change.
F-03 LOW  (fixed, docs)     Stale status of T01-06/07/08 (merged as PR #25,
     #27, #29) in TASKS.md, this file and the architecture notes.
F-04 DOCUMENTED LIMITATION  Backend integration tests (PostgreSQL/Redis,
     363) not run locally (the database belongs to the running runtime);
     they passed in CI on main 2af531b and the backend is unchanged.
F-05 DOCUMENTED LIMITATION  D18 Chromium journeys not run.
F-06 DOCUMENTED LIMITATION  T01-09B BG-1 … BG-5 and T01-09C BG-T1 … BG-T3.
F-07 ACCEPTED DEVIATION     D9C-1 tenant Sign-in security location.
```

**Verification:**

```text
Frontend 1243/1243 (90 files; --maxWorkers=8, twice); prettier, eslint (0
warnings), tsc, next build: pass; bundle scan: no server value, cookie name
or fixture value. Backend (no database): 454 passed, 363 skipped (the
integration tests); ruff, ruff format, mypy (188 files), import-linter
(2 kept), uv lock --check: pass. gitleaks 8.30.1 (repository-pinned) over all
refs: no leaks; gitleaks self-test: passed. git diff --check: clean.
CI evidence for main 2af531b: backend, frontend, secrets, repo, docker,
CodeQL, audits and ci-ok all succeeded.
Not run: D18 Chromium journeys; CI on this branch (not pushed).
```

---

# 9A. PHASE 02 — ADMISSIONS MVP (re-sequenced, L1)

Sources: [PHASE-02-MASTER-READINESS.md](docs/architecture/PHASE-02-MASTER-READINESS.md), [PHASE-02-1-COURSES-LEADS-READINESS.md](docs/architecture/PHASE-02-1-COURSES-LEADS-READINESS.md), [ADR-0020](docs/adr/0020-courses-and-leads.md). TASKS.md "PHASE 02 — ADMISSIONS MVP" is the slice order.

| Slice | Description | Status |
|---|---|---|
| 02-1 | Courses + Lead Management | `COMPLETED` (PR #32, `2ea72f6`; D18 not run) |
| 02-2 | Applications → Documents → Admission → Student | `COMPLETED` (PR #32, `2ea72f6`; D18 not run) |
| 02-C | Onboarding enablers | `IN_PROGRESS`: **platform part** (PLAT-04/05/06 minimal, `feat/platform-tenant-management`) built and tested, review pending browser checks (§10 T02-04); **tenant part** (UI over the T01-08 API) `IN_PROGRESS`: ADMIN-05/06 Users, ADMIN-07 Roles & Permissions (read-only) and ADMIN-03/04 Campuses implemented and passing automated checks, none browser-verified (INC-50; §11 T03-03, T03-04, T03-05) |
| 02-3 | Seed + demo hardening | `COMPLETED` for the seed commands and automated verification (2026-10-31; uncommitted on `feat/platform-tenant-management`). `pnpm db:seed` and `--tag demo2` were run on the disposable `mti360_seed_verification` database, with repeat and invalid tags refused and 21 API isolation checks passed. **Browser verification is separate and pending** (docs/runbooks/demo.md §7). See 02-3 below |
| 02-4 | Public enquiry | `IN_PROGRESS` (2026-11-01, uncommitted on `feat/platform-tenant-management`; [ADR-0024](docs/adr/0024-public-enquiry.md)): implemented; **all automated tests pass** (backend 1480, frontend 1630; migrations 0012 and 0013 on `mti360_test`); **browser checks E1–E12 pass and accepted** (headless Chromium, 2026-11-01); branded public 404 implemented and verified. Pending: E13 (screen reader) and legal review of the consent wording. See 02-4 below |
| 02-5 | Finance-lite | `IN_PROGRESS`: merged to `main` by PR #34 (`a5bd01a`, 2026-10-11); backend, frontend, integrity tests and development seed tested locally before the merge; real print output checked by V-02 (PR #35). Outstanding: a recorded CI and CodeQL result (none recorded for PR #34) and the D18 Chromium journeys ([ADR-0022](docs/adr/0022-finance-lite.md)) |
| 02-6 | Batches | `IN_PROGRESS` (2026-11-20, uncommitted on `feat/platform-tenant-management`; [ADR-0025](docs/adr/0025-batches.md)): migration 0014, batch API, ACA-05/06/07, Student 360, admissions integration and the batch demo seed implemented; **all automated tests pass** (backend 1547, frontend 1672); **browser-verified** on `mti360_seed_verification` (2026-11-20: workflow, 64 responsive x theme cells, roles, campus scope, tenant isolation); production build passes. Pending: commit and review, CI, development database migration (needs approval). See 02-6 below |

**Delivery order (2026-10-10, ADR-0022):** 02-5 is delivered ahead of 02-3 and 02-4. No identifier is renumbered (TASKS.md, "Delivery-order change").

### 02-1 — Courses + Lead Management

**Status:** `READY_FOR_REVIEW` on `feat/phase-02-1-courses-leads` (from `main` `9009db5`; PR #32, not merged; CI results in 02-2 below). Merge with **Create a merge commit**.

> **Update 2026-10-10:** `COMPLETED`, merged to `main` by PR #32 (merge commit `2ea72f6`). See "Post-merge verification" under 02-2.

**Implementation:**

```text
Database   migration 0009: courses (institute-wide, no campus), leads (campus
           nullable = institute pool), lead_follow_ups, lead_activities
           (append-only); realm-agnostic tenant RLS; composite tenant FKs;
           no DELETE; activities SELECT/INSERT only; mti_readonly reads
           courses only; 6 permissions; ADMISSIONS_MANAGER and COUNSELLOR
           cloned into every tenant; Owner/Admin clones extended; upgrade
           refuses a custom-role name clash; downgrade documented as lossy
Backend    modules courses and leads (router → service → domain →
           repository); core helpers campus_visibility(), TransitionTable,
           record_activity(), escape_like; 20 routes; 7 domain audit events
           (no personal values); mark_application_started() for 02-2
Frontend   tenantApiRead() (tenant cookie only), page gate, T02/T03
           templates and form layout, useListParams, StatusTransitionDialog,
           MemberPicker, ActivityFeed; ACA-01/02/03, GROW-08 list + ADM-02
           board, lead create/edit with the duplicate warning, GROW-09 detail
           with status, assignment, follow-ups and notes; navigation
           requirement map (course.read, lead.read); demo badge removed
Seed       Konkan: admissions manager, two campus counsellors, 5 courses
           (draft/active/archived), 17 leads across the pipeline (pool and
           campus, assigned and not, a duplicate pair, overdue/today/
           upcoming follow-ups, notes); Coromandel: 2 courses, 3 leads
Docs       ADR-0020; INC-44/45/46; TASKS.md L1 re-sequencing; the two
           readiness reports committed
```

**Deviations from the blueprint (recorded in ADR-0020 §13):**

```text
D-1  OpenAPI-generated types not adopted (Y9): hand-typed contracts, as
     T01-09A; no new dependency (TanStack Query, Zod, generator) added.
D-2  Board "Show more" is a link to the list filtered by that status, not
     in-column paging.
D-3  Lead detail stacks main → side → activity below desktop (DOM order),
     instead of mobile Tabs; no sticky "Change status" (header actions stack
     full width on mobile).
D-4  The "today" follow-up filter carries the browser's UTC offset in the
     URL (an integer) because the server cannot know the time zone.
D-5  LeadListItem also carries the owner membership ID and campus ID (the
     row "Assign…" needs the current assignment).
```

**Verification (local, 2026-10-08):**

```text
Backend   pytest 1059 passed (PostgreSQL + Redis integration tests run;
          REQUIRE_DATABASE_TESTS=1); ruff, ruff format, mypy (221 files),
          import-linter (2 kept), uv lock --check: pass; migration 0009
          up/down/clash-refusal/up in the test suite; alembic check clean
Frontend  vitest 1303 passed (97 files); prettier, eslint (0 warnings), tsc,
          next build: pass (on next 16.3.8)
Security  every new route in the cross-tenant registry with an explicit
          cross-tenant test (meta-test enforced); campus isolation, pool
          visibility, duplicate-warning privacy, audit metadata free of
          personal values; gitleaks 8.30.1 over all refs: no leaks
Audits    pnpm audit: clean apart from the documented braces exception (after
          patching next 16.3.6 -> 16.3.8 for six advisories that also affect
          main); pip-audit: no known vulnerabilities
Repo      git diff --check clean; marketing website hashes unchanged; no
          .env, compose or ACRS changes
Not run   D18 Chromium journeys (no browser runtime here); CI on the branch
          (not pushed); CodeQL (CI only)
```

### 02-2 — Applications → Documents → Admission → Student

**Status:** `READY_FOR_REVIEW` on `feat/phase-02-1-courses-leads`, implemented after the 02-1 baseline `ab02e7d` (code through `f190924`, plus the review fixes `8bc77c1`, `de005f8` and `4367542`; PR #32, not merged; CI below). The earlier `BLOCKED` status (the PostgreSQL/Redis integration tests had not run) is resolved: they ran and passed (see Verification). Merge with **Create a merge commit**. Decisions: [ADR-0021](docs/adr/0021-admissions-core.md).

> **Update 2026-10-10:** `COMPLETED`, merged to `main` by PR #32 (merge commit `2ea72f6`). The CodeQL re-run is no longer pending: CodeQL passed on the PR head `230dee2`. See "Post-merge verification" below.

**Implementation (commits):**

```text
5e755be  ADR-0021 (Y1–Y11, the L2–L7 locks)
aef9ae0  build: boto3 (S3 client) and python-multipart
e6d1ce8  migration 0010: tenant_sequences, stored_files, applications,
         application_documents, application_activities, students,
         admissions; tenant RLS, composite tenant FKs, no DELETE, nothing
         for mti_readonly; 9 campus-scoped permissions and role grants;
         domain rules and the upload validation pipeline
d6aefe2  ObjectStorage boundary (S3 adapter, in-memory fake); lead
         APPLICATION_STARTED / ADMITTED transitions
a429d28  19 API routes: applications, documents, students (Student 360)
27d4a80  frontend: multipart client, proxy body cap (11 MiB), download
         headers, T05 WizardTemplate
e89ab78  screens ADM-05 … ADM-14
f190924  development seed (Konkan: five applications across the stages;
         Coromandel: one admitted student)
```

**Verification (local, 2026-10-10, combined 02-1 + 02-2 code at `f190924`; `80ce5e7` changed documentation only):**

```text
Backend   REQUIRE_DATABASE_TESTS=1 pytest against mti360_test (never the
          development database mti360), PostgreSQL + Redis (database 1):
          1150 passed, 0 failed, 1 skipped (the real-S3 test, no TEST_S3_*
          in that run; run separately below). Covered, all passing:
          - migration round trips: all 10 down/up tests, including 0010
            (02-2) and 0009 (02-1)
          - RLS, privileges, schema: admissions (7), courses/leads (5),
            tenancy (17), RBAC (21)
          - tenant isolation: tenancy isolation (33), admissions
            cross-tenant (10), courses/leads cross-tenant (12), the
            cross-tenant route registry meta-tests (3)
          - permissions: session permissions (7), authorization registry
            (23), authorization engine (12)
          - 02-2: applications API (10), documents API (16), students API
            (3), admissions domain (31), dev seed (3) and seed contract (32)
          - 02-1 regression: leads API (20), courses API (8), courses/leads
            domain (174)
          An earlier run in the same session, with no database running,
          gave 689 passed / 462 skipped; superseded by this run.
S3        test_s3_storage + test_object_storage against the running local
          SeaweedFS (one object under mti360-tests/, deleted again;
          anonymous access refused): 4 passed
Alembic   alembic heads: 0010 (single head); alembic check against
          mti360_test: no new upgrade operations detected
Static    ruff check, ruff format --check (266 files), mypy (265 files),
          import-linter (2 kept, 0 broken), uv lock --check: pass
Frontend  vitest 1349 passed (100 files); prettier, eslint
          (--max-warnings=0), tsc (next typegen), next build: pass
Repo      check:landing (marketing website unchanged), check:env,
          actionlint 1.7.12: pass; git diff --check clean; no .env,
          compose, infrastructure, ACRS or marketing files changed since
          ab02e7d; no files deleted
Security  gitleaks 8.30.1 over all refs: no leaks; self-test passed
Audits    pnpm audit: only the documented braces exception;
          pip-audit 2.10.1: no known vulnerabilities
Review    manual review of ab02e7d..f190924 (document upload/download,
          queue campus scope, application create/review/admit, student
          linking, migration 0010 RLS and grants). An earlier version of
          this line said "no defects found"; the final reviews found two
          high-severity defects and one medium, fixed in 8bc77c1 and
          de005f8 (below)
Not run   D18 Chromium journeys. The running local api and frontend
          containers predate Phase 02-1 and were not rebuilt. CI and the
          docker job ran later on PR #32 (below).
```

**Defect found in the final review — fixed in `8bc77c1` (`fix: bound PDF validation work and run it off the event loop`):**

```text
Finding   High: PDF upload validation denial of service. A holder of
          document.upload (system roles include Counsellor) could send a
          small crafted PDF that was accepted after minutes of CPU on the
          API event loop, stalling the worker:
          - no total decompression budget across object streams (16 MiB
            per stream only): 640 KiB took ~49 s, 10 MiB est. ~13 min;
          - stream-dictionary lookup rescanned from the file start
            (quadratic): 256 KiB of "stream" keywords took ~68 s;
          - validate_upload ran synchronously in the async handler.
Fix       INFLATED_TOTAL_MAX_BYTES = 32 MiB across all object streams of a
          PDF (plus the 16 MiB per-stream limit; each stream inflates only
          into the remainder); OBJECT_STREAMS_MAX = 256 per PDF; either
          bound stops at once with the existing pdf_unreadable 422.
          Linear stream scan. Truncated/unterminated object streams fail
          closed. service.check_upload runs validation in a worker thread
          (anyio.to_thread.run_sync). No dependency added; size,
          extension, MIME, magic-number, active-content, authorization and
          storage checks unchanged.
Evidence  10 new tests (6 validation unit, 3 check_upload incl. a
          deterministic worker-thread check, 1 upload API case: 422
          pdf_unreadable, nothing stored); 6 of them fail against the
          previous validation module. Focused: 40 unit passed, documents
          API + storage 20 passed. Full backend, REQUIRE_DATABASE_TESTS=1
          against mti360_test with TEST_S3_* set: 1161 passed, 0 failed,
          0 skipped. ruff, ruff format, mypy (266 files), import-linter
          (2 kept), uv lock --check: pass. Measured worst cases after the
          fix (10 MiB files): 2-3 s in the worker thread.
Residual  - Up to ~3 s CPU per hostile upload remains; the name scan holds
            the GIL, so the event loop shares CPU with it (not blocked)
            and latency can degrade under many concurrent hostile uploads.
            Mitigated by the 30 uploads / 10 min per-member rate limit;
            full isolation (separate scanning process) belongs with the
            deferred malware scanning.
          - A legitimate PDF with more than 256 object streams or more
            than 32 MiB of object-stream content is refused as
            unreadable (not expected for admission documents; revisit
            with real files).
          - Multipart parsing of the (capped) body still runs on the event
            loop (Starlette's parser).
          - The PDF checks stay heuristic, not a full parser.
```

**Defects found in the pre-push review — fixed in `de005f8` (`fix: close the PDF object-stream inspection bypass and bound the name scan`):**

```text
Finding   High: PDF active-content detection bypass. Script hidden in a
          compressed object stream was accepted when the stream's
          dictionary held the text "obj" (valid syntax: /Note (obj),
          /objx 1), because the dictionary was located by searching back
          for "obj"; or when "stream" was followed by CR alone or a space
          before LF (not conforming, but accepted by lenient readers),
          because only LF and CRLF were recognised. Present since a429d28;
          confirmed against the module before the fix.
Finding   Medium: name-scan memory. _names() built a list of every name of
          the file before de-duplicating: a 10 MiB file of short names
          peaked at 146 MiB (90 MiB with #-escaped names, 185 MiB with
          two large object streams), per concurrent upload.
Fix       One forward scan of whole tokens: indirect-object headers
          (N G obj) and the stream keyword. A stream's dictionary is the
          text since the later of the two. The line end after stream may
          be CRLF, LF or CR, with spaces or tabs before it; an object
          stream without one, or without endstream, is pdf_unreadable.
          Fail closed: every /ObjStm declaration must belong to an object
          stream that was decompressed and inspected, and none may occur
          inside one; otherwise pdf_unreadable (declarations in strings,
          on objects without a stream, behind a misleading header).
          Incremental name scan: only watched or #-escaped names reach
          Python; only counts of the 12 watched names are kept. Limits
          (32 MiB total, 16 MiB per stream, 256 streams), the worker
          thread and all other upload checks unchanged. No dependency.
Evidence  22 new tests: 20 unit (text-like "obj" x3, line ends x5, unmatched
          declarations x7, ordinary PDFs, watched-name counts, name-scan
          memory x3 by allocation tracing, not wall clock) and 2 upload API
          cases (hidden script -> 422 pdf_active_content, unmatched
          declaration -> 422 pdf_unreadable; nothing stored). All 13
          hostile PDFs among them are accepted by the previous module.
          The linear-scan test also covers a flood of object headers.
          Focused: unit 649 passed; documents API + S3 + validation 83
          passed. Full backend at de005f8, REQUIRE_DATABASE_TESTS=1
          against mti360_test with TEST_S3_* set: 1183 passed, 0 failed,
          0 skipped. ruff, ruff format, mypy (266 files), import-linter
          (2 kept), uv lock --check: pass. Measured (10 MiB hostile files,
          this machine): name-scan peak ~0 MiB (was 90-185 MiB); worst
          case ~2.2 s (#-escaped names), others 0.4-1.5 s.
Residual  - Still a heuristic token scan, not a PDF parser. It does not
            resolve indirect /Length, decode non-Flate filters (such object
            streams are refused), or interpret strings and comments, so a
            declaration in either is refused (fail closed) rather than
            ignored; a legitimate PDF with "/ObjStm" in a string or comment
            is refused as unreadable.
          - CPU per hostile upload (up to ~2-3 s, GIL shared with the event
            loop) and the deferred malware scanning are unchanged (above).
```

**CI on PR #32 and the CodeQL alerts — fixed in `4367542` (`fix: resolve the CodeQL alerts on email validation and the seed email guard`):**

```text
CI        at 9f1da62: backend, frontend, docker (image build + smoke),
          repo, secrets, pip-audit, pnpm audit, CodeQL analyze (python,
          javascript-typescript): pass. CodeQL check: fail, 3 new
          high-severity alerts (read from the check run's annotations).
Alert 1   py/polynomial-redos, app/modules/identity/domain.py:70: the
          email pattern ^[^@\s]+@[^@\s]+\.[^@\s]+$ was quadratic
          (40 000 chars ~2.6 s); new source: lead/application emails via
          leads.domain.clean_email. Latent: the 254-character limit runs
          first (~0.1 ms). Fixed: unambiguous [^@\s]++@[^@\s]++ plus a
          separate inner-dot check; same strings accepted and refused.
Alerts 2-3 py/incomplete-url-substring-sanitization, seed_admissions.py:154
          and seed_applications.py:195: the development-email guard used
          endswith("example.com"), so notexample.com passed. Fixed:
          is_development_email (example.com or a subdomain).
Evidence  15 new tests (email edge cases, exhaustive equivalence with the
          earlier rule up to six characters, linear time on hostile
          input, lookalike seed domains, the domain helper); the new
          cases fail against the earlier code. No alert suppressed. Full
          backend at 4367542, REQUIRE_DATABASE_TESTS=1 against
          mti360_test with TEST_S3_* set: 1198 passed, 0 failed,
          0 skipped. ruff, ruff format, mypy (266 files), import-linter
          (2 kept), uv lock --check: pass. CodeQL re-run pending (not
          pushed).
Note      app/core/config.py keeps the earlier email pattern for an
          operator-set configuration value (trusted input; not flagged).
```

**Known limitations and accepted risks (ADR-0021):**

```text
- Malware scanning deferred (L5): explicit risk acceptance with compensating
  controls (type allow-list with magic numbers, PDF active-content and
  encryption refusal, size limit, private generated keys, attachment-only
  downloads with nosniff and a sandbox CSP); revisit before the first
  production tenant.
- Orphaned objects: a failed commit after the upload can leave a private,
  unreferenced object under the tenant prefix; reconciliation job deferred.
- Cross-campus student visibility not modelled (a student is visible at
  the home campus only).
- Per-course document checklists deferred (fixed document-type list, Y4).
- INC-47: DOCUMENT_VERIFICATION and ELIGIBLE are reserved, not used.
```

**Review observation (not a defect; as specified in ADR-0021 §3):** creating an application from a lead prefills the lead's details for a holder of `application.create` without checking `lead.read`. Every system role holding `application.create` also holds `lead.read`; a custom role granted only `application.create` could read a lead's details through prefill. Decide whether to require `lead.read` for `lead_id` before custom roles are offered.

**Post-merge verification (2026-10-10, `main` at `2ea72f6`, read-only):**

```text
Repo      main = origin/main = 2ea72f6; working tree clean
Backend   pytest without TEST_DATABASE_URL: 733 passed, 0 failed,
          465 skipped (the PostgreSQL/Redis integration tests; not run
          locally in this check)
Frontend  vitest: 1349 passed (100 files)
CI        2ea72f6: backend (REQUIRE_DATABASE_TESTS=1, so the
          integration tests ran), frontend, docker, repo, secrets,
          pip-audit, pnpm audit, CodeQL analyze (python,
          javascript-typescript), ci-ok: all success. PR head 230dee2:
          the same plus the CodeQL check: success
Runtime   local mti360-api:local built 2026-09-26, mti360-frontend:local
          2026-09-29; the running API returns the default 404 for
          POST /api/v1/auth/login (T01-04) and GET /api/v1/campuses
          (T01-08): the images predate T01-04 and do not represent main.
          Not rebuilt
Not run   D18 Chromium journeys: no in-repository harness exists (D18:
          out-of-repository in T01, in-repository Playwright in Phase 16)
          and the runtime is stale. The real-S3 test is not in CI (no
          TEST_S3_*); it last passed locally at 4367542
Found     no security or functional regression
```

### 02-5 — Finance-lite

> **Update 2026-10-28 (R0 tracker correction):** merged to `main` by PR #34 (merge commit `a5bd01a`, 2026-10-11; branch head `bea73e6`). The status stays `IN_PROGRESS` because the slice's own completion items are not recorded: a CI and CodeQL result for PR #34, and the D18 Chromium journeys. The real print output was checked later by V-02 ("V-02 Fix 1" below, PR #35).

**Status:** `IN_PROGRESS` on `feat/phase-02-5-finance-lite` (at the time: not merged, not pushed; since merged, see the update above). The plan is in [PHASE-02-5-FINANCE-LITE-READINESS.md](docs/architecture/PHASE-02-5-FINANCE-LITE-READINESS.md), and the decisions in [ADR-0022](docs/adr/0022-finance-lite.md) with the addendum R1–R3. It is delivered ahead of 02-3 and 02-4.

```text
Specification Ready   yes (ADR-0022 + addendum R1-R3, readiness plan, INC-48, INC-49)
Design Ready          no (screens use the T02/T03/T04 templates; no design)
Implemented           backend: yes (migration 0011, 16 routes)
                      frontend: yes (FIN-02 … FIN-08, print views, Student 360 Fees)
                      seed: yes (Konkan and Coromandel finance data, a03399e)
Tested                locally: backend (incl. concurrency, rollback and
                      invariant tests, seed contract) and frontend suites,
                      lint, types, build, migration check (2026-10-11,
                      below); not in CI
Verified              no — D18 Chromium journeys not run
Production Ready      no — and conditional on confirming the tax treatment
                      (ADR-0022 §2, INC-48) and the receipt FY date basis
                      (ADR-0022 §3, INC-49)
```

**Implemented (2026-10-11):**

- **Backend** (commits `200cd61` … `8026e43`): sequences in `app.core` with the IST financial-year period; migration `0011_finance_lite`; 7 permissions and the two finance role templates; fee structures; fee invoices, offline payments, receipts and the summary, with R1 (`recorder_cannot_reverse`, `recorded_by_me`), R2 (no student-fees route) and R3 (`idempotency_key` in the JSON body; replays 200; reuse 409).
- **Frontend:** the finance API client, string-only paise parsing, and the released requirement map (Fee Structure, Invoices, Payments, Outstanding; Refunds and Reports stay `UNRELEASED`).
  - FIN-02/03: fee structures (list, detail, create, edit draft, activate, archive).
  - FIN-04/05: fee invoices (filters in the URL), detail with record payment, cancel and a print view. Issuing is opened from Student 360 Fees.
  - FIN-06/07: payments, the clearance flow (confirm or fail a cheque or demand draft), reversal (hidden for the recorder; the server's 422 explained) and the printable receipt (cancelled after reversal).
  - FIN-08: outstanding fee invoices under the server's summary strip.
  - Student 360 Fees: reads `GET /invoices?student_id=…`, raises a fee invoice for an admission without a live one, and links to record a payment.
  - The idempotency key is created once per form, travels in the JSON body and is reused on retry until success.
  - Print views use a new `data-print-region` / `data-print-hide` rule in `globals.css`, which prints the region in Light-theme ink from tokens.

**Verification run (2026-10-11, local):**

```text
Backend (REQUIRE_DATABASE_TESTS=1, at 8026e43)  1278 passed, 1 skipped (S3 not configured)
ruff check / format, mypy, import-linter       pass
Frontend vitest                                105 files, 1442 tests passed
Frontend eslint, tsc (typecheck), prettier     pass
Frontend next build                            pass (12 /app/finance routes)
CI, CodeQL                                     NOT RUN (not pushed)
D18 Chromium journeys (390/768/1024/1440,
  Light/Dark, print preview)                   NOT RUN (no in-repository harness)
```

**Second local session (2026-10-11):**

- **`1cfc137` — financial-integrity tests** (`test_finance_integrity.py`, 12 tests, PostgreSQL):
  - parallel confirmations of one cheque take effect once;
  - confirm racing fail settles on one outcome;
  - six parallel confirmations get unique, gap-free receipts;
  - two reversers racing on one payment restore the balance once;
  - a reversal or a cancellation racing a payment keeps the balance valid;
  - an issue or a confirmation failing at its last step (a Python or PostgreSQL error) rolls back fully, with no number consumed;
  - `0 ≤ paid_minor ≤ total_minor` and `paid_minor = Σ CONFIRMED` after every transition;
  - the database refuses an out-of-range UPDATE.

  No production code or constraint was changed.
- **`a03399e` — development seed** (readiness plan §8, `app/seed_finance.py`, `database/seeds/dev.json`):
  - Konkan: two finance members and six more admitted students. Fee structures for every active course, plus a draft and an archived one. Fee invoices that are paid, partly paid, unpaid and overdue, cancelled and replaced, and adjusted. One pending cheque, one failed demand draft and one reversed transfer. One admitted student is left to bill.
  - Coromandel: one fee invoice and one payment.
  - The seed is validated against the API's rules before writing. Numbers come from the shared allocator. Dates are relative to the run in IST. A rerun is refused.
  - Tests: 36 unit contract tests (31 refusal cases, one valid boundary case, and the committed file's coverage) and 3 database tests (consistency with admissions, students, courses, campuses and structures; campus and tenant boundaries over the API; determinism across two runs; rerun refused without changes). The commit message says "33 refusal cases"; the correct number is 31.
- **Docs:** ADR-0022 implementation notes; DESIGN-SYSTEM.md §16.1 (print-region rule); TASKS.md.

**Verification run (2026-10-11, second session, local; database `mti360_test`, Redis db 1):**

```text
Backend pytest, REQUIRE_DATABASE_TESTS=1 (at a03399e)   1329 passed, 0 failed, 1 skipped
                                                        (real-S3 test; no TEST_S3_*)
  of which new: integrity 12, seed 39 (unit 36, database 3)
  after Task 1 only (at 1cfc137):                       1290 passed, 1 skipped
ruff check, ruff format --check, mypy (293 files),
  lint-imports (2 contracts kept)                       pass
alembic: heads 0011 (single); test DB at head;
  alembic check: no new upgrade operations              pass
  (0011 down/up/clash round-trip runs in the suite)
Frontend vitest                                         105 files, 1442 tests passed
Frontend prettier, eslint (0 warnings), tsc             pass
Frontend next build                                     pass (12 /app/finance routes)
check:landing, check:env, check:lock                    pass
Seed against the development database (CLI)             NOT RUN (V-02 owns the dev stack);
                                                        seed() exercised against mti360_test
CI, CodeQL                                              NOT RUN (not pushed)
D18 Chromium journeys and real print preview            NOT RUN (V-02)
```

**Pre-PR review (2026-10-11, local, at `2302f0f` + this commit):**

- **Branch:** 10 commits on `origin/main` (`53df30b`), which has not moved; 102 files changed. The marketing site, ACRS and RevenueOS are untouched. There are 16 finance routes, each behind one permission, and nothing out of scope (no GST, refunds, gateway, instalments or discounts).
- **Cancellation contract (authoritative):**
  - With a `PENDING` or `CONFIRMED` payment: 422 `VALIDATION_ERROR` with exactly one detail, `status/open_payments`.
  - An invoice already cancelled: `status/invalid_transition`.
  - Nothing is written in either case.

  The backend, the frontend and ADR-0022 agree. Readiness plan J5 is corrected (it said `invalid_transition`). New tests pin the contract: `test_the_cancellation_refusal_contract` (backend) and the frontend "already cancelled" case.
- **Seed safety:**
  - The file is fully validated before any write, and a seeded email refuses the whole run before any write.
  - The seed only inserts. Every institute is new, so no existing row is overwritten or deleted, and no existing sequence is touched.
  - Each institute is seeded in one transaction. A new failure-injection test shows that an error after its finance rows are written leaves no finance rows, no sequence numbers and no campuses for it, and the rerun is refused without changes.
  - Known limitation (D16 structure, not new): users and the tenant row are committed before the institute transaction. A mid-run failure therefore needs a development-database reset before seeding again.
- **Seed CLI against the development database: NOT RUN.** A read-only check found `mti360` in the MTI container empty (no tables, no `alembic_version`), and there is no `backend/.env` that names a target. Running the CLI would first need a migration and the object storage started: V-02 work that needs its own approval.

```text
Backend pytest, REQUIRE_DATABASE_TESTS=1     1331 passed, 0 failed, 1 skipped (real-S3 test)
ruff check, ruff format --check, mypy (293), lint-imports (2 kept)   pass
alembic heads 0011 (single); alembic check (mti360_test)            no new operations
Frontend vitest                              105 files, 1443 tests passed
Frontend prettier, eslint, tsc, next build   pass
check:landing, check:env, check:lock         pass
CI, CodeQL, D18 journeys, real print preview NOT RUN
```

**Outstanding:** push, CI and CodeQL; and the V-02 browser journeys, including a real print preview. (2026-10-28: pushed and merged by PR #34; the real print preview was checked by V-02 Fix 1; a CI and CodeQL result and the D18 journeys are still not recorded.) "Raise fee invoice" on FIN-04 still links to Students, with no student or admission picker (unchanged by design).

**Approved decisions:**

- **S1:** the identifier stays 02-5, and the slice is delivered ahead of 02-3 and 02-4.
- **F1:** non-tax fee invoices; no GST or tax features.
- **F2:** Indian financial-year numbering (`INV-FY2026-27-nnnnn`, `RCT-FY2026-27-nnnnn`; IST boundary; gap-free).
- **F3:** cheque and DD payments are `PENDING` until clearance; failure requires a reason.
- **F4:** INR, integer paise.
- **F5:** line adjustments at issue are recorded against the structure values.
- **F6:** one live fee invoice per admission.
- **F7:** the recorder cannot reverse their own payment.
- **F8:** no step-up in the MVP.

**Carried verification gaps:** D18 browser journeys, the stale local images, and the real-S3 test outside CI (above). A separate task, V-02 Runtime and browser verification, is proposed and not approved (readiness plan §13).

**V-02 Fix 1: blank invoice and receipt prints (2026-10-14, branch `fix/v02-print-region-visibility`, not pushed):**

- **Defect (found by V-02):** every invoice and receipt print came out blank (PDFs of 1.3 KB). `body:has([data-print-region]) *` has specificity (0,1,1) and outranked `[data-print-region] *` at (0,1,0), so the print rule hid the document too.
- **Fix (`globals.css`, print block only):**
  - The hide rule is wrapped in `:where()`, which gives it zero specificity.
  - The page background is set to `--white` in print. Without it, Dark mode printed a dark page when the browser's "Background graphics" option was on. `transparent` is not enough, because the Dark theme's `color-scheme` darkens the canvas.
  - Screen styles are unchanged.
- **Contract test:** `globals.test.ts` adds 2 tests: the cascade (they fail on the old CSS) and the paper background.
- **Real print output:** checked with the out-of-repository V-02 Chromium harness against the running development app. This covered 4 documents (an adjusted invoice, a cancelled invoice, a receipt and a reversed receipt) at 390 and 1440 px, in Light and Dark. All 16 cases pass:
  - The region and all its descendants are visible.
  - The shell, navigation and Print/Back controls are hidden.
  - The expected text is present.
  - Each print is one A4 page of 83–107 KB, with Light ink in both themes.
  - The PDFs, with backgrounds off and on, were inspected visually.
  - The seed was not rerun and no data-changing journey was repeated. One sign-in was made as the finance manager.
- **Checks:**

```text
Frontend vitest                              105 files, 1445 tests passed
Frontend prettier, eslint, tsc, next build   pass
Chromium print (V-02 harness, 390/1440 x Light/Dark x 4 documents)   16/16 pass
```

Merged into `main` by PR #35 (merge commit `7fb3281`).

**Dependency security remediation (2026-10-24, branch `fix/dependency-security-remediation`, from `7fb3281`, not pushed):**

- **Why:** the Audit workflow (reporting only) failed on PR #35. The advisories were published after the lockfiles last changed and affect `main` too.
- **Frontend (direct pins, same majors, all at least 7 days old):** next 16.3.8 → 16.4.2, eslint-config-next 16.3.6 → 16.4.2, vitest 4.1.11 → 4.1.12, vite 8.3.0 → 8.3.4, jsdom 30.1.0 → 30.1.3.
- **Frontend (transitive, in range, no overrides):** undici 8.10.2 → 8.12.2 (via jsdom 30.1.3), zod 4.6.5 → 4.6.7 (lockfile refresh of eslint-plugin-react-hooks' `^4.0.0` range), @vitest/mocker 4.1.11 → 4.1.12 (via vitest).
- **Resolved (15):**
  - next: GHSA-2464-fhr4-w9xw, GHSA-673q-mjm6-r5xr (critical), GHSA-p3m5-59mp-jv5r.
  - vite: GHSA-587h-7wmj-h5pm, GHSA-698v-4r3x-3vcv, GHSA-r825-w8mm-5pxw, GHSA-rq7h-c2jc-7f22, GHSA-vfpm-58rq-9qcg, GHSA-9jrq-w75r-8gcw.
  - @vitest/mocker: GHSA-qxg6-89mg-rqv8, GHSA-xp26-3454-mjgp.
  - zod: GHSA-mrhx-c7xc-m3w5.
  - undici: GHSA-xjj6-f33q-929c, GHSA-4qv8-2p9j-2685, GHSA-f72v-6w45-q472.
- **Not resolved: certifi PYSEC-2026-4320** (locked 2026.7.22, fixed in 2026.10.19). The fix was published on 2026-10-19, inside the 7-day `exclude-newer` cooldown (T00-02 D7), so `uv lock --upgrade-package certifi` makes no change. It becomes eligible on 2026-10-26. The cooldown was not bypassed.
- **Unchanged:** the braces exception GHSA-vfj7-8cjw-p6xm is still needed (same chain through eslint-config-next 16.4.2; no patched braces). Only its comment's versions were updated.
- **Checks:**

```text
pnpm audit                                   No known vulnerabilities found
pip-audit 2.10.1 (as in audit.yml)           1: certifi PYSEC-2026-4320 (above)
Frontend vitest                              105 files, 1445 tests passed
Frontend prettier, eslint, tsc               pass
Frontend next build                          pass (Next.js 16.4.2, Turbopack)
Backend pytest                               806 passed, 526 skipped (no test database configured)
Backend ruff, ruff format, mypy, import-linter, uv lock --check   pass
Marketing website hashes                     unchanged
Not run                                      backend integration tests; Chromium journeys; CI
```

Merged into `main` by PR #36 (merge commit `810677a`). certifi PYSEC-2026-4320 is still open until its fix clears the cooldown (2026-10-26).

**Next.js security update (2026-11-21, uncommitted on `feat/platform-tenant-management`; a separate change from 02-6):** `next` and `eslint-config-next` 16.4.2 -> **16.4.6** (React and React DOM stay 19.2.8). Fixes the seven moderate advisories for `>=16.x <=16.4.4` (first patched 16.4.5), among them GHSA-pc58-hwjq-p385, which applies to the `/api/v1/*` proxy; the npm advisory database reports none for 16.4.6. `pnpm-lock.yaml` changes only the Next.js family (`next`, `@next/env`, `@next/eslint-plugin-next`, 8 `@next/swc-*` binaries, `eslint-config-next`) and their integrity hashes — no other package moved. The API proxy no longer forwards the upstream `Content-Length` (the server frames the streamed body; request-size checks unchanged). Verified: frontend 1675 passed (PowerShell), eslint, Prettier, typecheck, and `next build` on the first attempt with the advisory gate gone.

**Port isolation and startup preflight (2026-10-24, branch `fix/port-isolation`, from `810677a`, not pushed):**

- **Why:** another local project listens on `[::]` / `[::1]` ports 3000 and 8000. MTI 360 could still bind `127.0.0.1` on those ports, and `localhost` (`::1` first on Windows) sent requests to the other service. With no `frontend/.env.local`, the native frontend's default API target was `http://localhost:8000`.
- **Host-port policy (container ports unchanged):** frontend 3100, API 8100, PostgreSQL 15432, Redis 16379, S3 18333, Mailpit SMTP 11025 / UI 18025. No object-storage console port is published (admin UI disabled).
  - Applied in `compose.yaml`, `.env.example`, `backend/.env.example`, the `Settings` defaults, `frontend/.env.example`, `src/lib/env.ts` (`http://127.0.0.1:8100`), the root and frontend dev scripts, and the CI test-database script.
  - Service targets use `127.0.0.1`. `CORS_ALLOWED_ORIGINS` / `APP_BASE_URL` use `http://localhost:3100`.
  - The `api` container now also receives `S3_ENDPOINT_URL=http://object-storage:8333` and `FRONTEND_PORT`-based CORS and base URL.
- **Preflight (`scripts/port-preflight.mjs`):**
  - `pnpm dev`, `pnpm infra:up` and `pnpm stack:up` run it first; `pnpm ports:check` runs it alone.
  - It is read-only. It probes `127.0.0.1`, `0.0.0.0`, `::1` and `::` by an instant bind, recognises MTI 360 containers through `docker compose ps`, flags OS-reserved ports, and in `dev` mode checks the backend and frontend settings against the ports.
  - It never stops, kills or restarts anything and never prints credentials.
- **Tests:** 29 `node:test` cases (`pnpm test:scripts`, added to `pnpm test` and to the CI `repo` job) cover:
  - real sockets: free ports, IPv4 loopback, IPv4 wildcard, IPv6 loopback and IPv6 wildcard listeners;
  - MTI 360 ownership and its edge cases (a foreign IPv6 listener beside an MTI container, the wrong service, a non-loopback publish, reserved ports);
  - mode rules, configuration drift without leaking credentials, and the template / Compose / script defaults agreeing.
- **Local files not changed:** the root `.env` still sets the old infrastructure ports, and `backend/.env` still targets them and allows origin `localhost:3000`. `pnpm ports:check` reports exactly this.
- **Checks:**

```text
pnpm test:scripts                             29 passed (IPv6 cases ran)
docker compose config (template, both profiles)   valid; host ports as above
check:landing, check:env, check:lock          pass
Frontend vitest                               105 files, 1445 tests passed
Frontend prettier, eslint, tsc, next build    pass
Backend pytest                                806 passed, 526 skipped (no test database configured)
Backend ruff, ruff format, mypy, import-linter    pass
Lockfiles, dependency pins (PR #36)           unchanged
Marketing website hashes, git diff --check    unchanged / clean
Not run                                       live runtime (no service started or stopped); backend
                                              integration tests; actionlint; CI
```

### 02-3 — Seed + demo hardening

**Status:** `COMPLETED` for the seed commands and automated verification (2026-10-31; uncommitted on `feat/platform-tenant-management`, beside the 02-C work; not pushed). **Browser verification:** pending, tracked separately (checklist B1–B15 in [docs/runbooks/demo.md](docs/runbooks/demo.md) §7). Scope from PHASE-02-MASTER-READINESS §22: "Repeatable demo · seed extension · seed tests · one command seeds the §21 demo"; no frontend, no database change.

**Implemented:**

- **One command:** `pnpm db:seed` (root `package.json`) runs `python -m app.cli seed`, which still refuses outside `APP_ENV=development`. It prints the institutes and accounts it created, never a password.
- **Repeatable demo without a reset:** `seed --tag TAG` loads the same fixtures as new institutes and accounts.
  - Tags are 1–16 lowercase letters or digits, and anything else is refused before any connection.
  - Institutes are named `… (TAG)`, and every member email becomes `local.TAG@….example`.
  - Earlier copies and other tenants are never changed, and a used tag is refused like an untagged second run. `system.seed.applied` records `tag`.
  - `app.seed.tag_seed` rewrites every member reference: members, lead owners and creators, application creators and reviewers, fee structures, invoices and payments.
  - The integration tests now load their per-test copies through it, replacing their private helper.
  - No reset or delete command exists. A full reset is still only `pnpm infra:reset`.
- **§21 demo runbook:** [docs/runbooks/demo.md](docs/runbooks/demo.md) maps each §21 step to the seeded Konkan and Coromandel accounts and records. Konkan stands in for "Coastal": Mumbai for Kochi, Ratnagiri for Visakhapatnam. `docs/runbooks/local-development.md` lists the command, and the `dev.json` comment points to it.
- **Unchanged:** the fixture content (it already covered every §21 step), the D16 rules (`.example` emails, random passwords never shown), migrations and dependencies.

```text
Backend seed contract (test_dev_seed_contract.py)   55 passed (12 new: §21 storyline step by step;
                                             a tag moves every member reference, by walking the
                                             whole fixture; 7 invalid tags refused; the command
                                             passes the tag, prints tagged names, never a password,
                                             refuses an invalid tag before seeding; --tag parsed)
Backend seed (test_dev_seed.py, mti360_test)  8 passed (1 new: a tagged copy loads next to an
                                             earlier one, which is unchanged; tag audited; a used
                                             tag is refused with nothing written; the new copy's
                                             Mumbai counsellor sees only its own institute's
                                             leads, and the earlier copy's lead is 404)
Backend full suite (mti360_test, database tests required, S3 set)  1370 passed, 0 failed, 0 errors,
                                             0 skipped (1357 + 13 new)
Ruff / Ruff format / import contracts / mypy  pass
Frontend                                      no frontend change (§22: none for 02-3); last full run
                                             109 files, 1591 passed
Development database                          untouched (counters and counts identical before/after)
Not run                                       the command against a development database (the
                                             existing one must not be reseeded); the §21
                                             walkthrough in a browser
```

**Isolated seed verification (2026-10-31; no code change needed):**
- **Disposable database:** `mti360_seed_verification` on the local PostgreSQL server. It was created with the statements of `02-test-database.sh` (owner `mti_owner`, the same grants), with its own bucket `mti360-seed-verification` and Redis db 2. Migrated with `pnpm db:migrate`.
- **Settings check:** before any write, the resolved settings named only that database and bucket.
- **Development data unchanged:** row-write counters, counts, audit events, revision `0011`, all 4 tenants (TEST included) and the 32 objects in the development bucket were identical before and after.
- The ADR-0023 data queries were not run.

```text
pnpm db:seed                       Konkan: 2 campuses, 8 members, 6 system roles, 5 courses, 17 leads,
                                   11 applications (DRAFT 1, SUBMITTED 1, CORRECTION_REQUIRED 1,
                                   APPROVED 1, ADMITTED 7), 30 documents, 7 students, 7 invoices,
                                   6 payments, 4 receipts; Coromandel: 1 campus, 2 members, 2 courses,
                                   3 leads, 1 application, 1 student, 1 invoice/payment/receipt;
                                   9 accounts; no password printed; exit 0
pnpm db:seed --tag demo2           "(demo2)" institutes, 9 ".demo2@" accounts; all counts doubled
                                   (tenants 2→4, users 9→18, leads 20→40, applications 12→24);
                                   first copy unchanged; audit tag = demo2; exit 0
pnpm db:seed --tag demo2 (again)   refused, exit 2; every count unchanged
pnpm db:seed (untagged again)      refused, exit 2
--tag Demo-2 | ../x | 17 chars     refused before connecting, exit 2; nothing written
API isolation (API on the disposable database; sign-in through password reset + Mailpit;
  passwords random, in memory only)  21/21 passed: Konkan copies share no lead/application/student;
                                   cross-copy lead, application and student 404 for the demo2 owner,
                                   Mumbai counsellor and Coromandel owner; original owner 404 on a
                                   demo2 lead; demo2 Mumbai counsellor sees no Ratnagiri lead (404);
                                   demo2 Coromandel sees its 3 leads only
Focused regression (seed contract, finance seed contract, seed integration, CLI bootstrap)  107 passed
Ruff / Ruff format / import contracts / mypy  pass
Frontend                           no frontend change; not re-run (last: 109 files, 1591 passed)
```

**§21 coverage:** every step maps to built screens and APIs (docs/runbooks/demo.md §6). Missing, and kept out of the demo:
- the dashboards: DASH-01 `/app` and ADM-01 (02-8) are `UNRELEASED` placeholders;
- drag-and-drop on the lead board;
- the 02-C administration screens are not merged yet.

**Outstanding (separate from completion):**
- The browser checklist B1–B15 at 390/768/1024/1440 in Light, Dark and System.
- Commit and review.
- Drop the disposable database and bucket when no longer needed. That is a destructive step, so do it on purpose.

### 02-4 — Public enquiry (V1)

**Status:** `IN_PROGRESS` (2026-11-01; uncommitted on `feat/platform-tenant-management`, beside the 02-C and 02-3 work; not pushed). Decisions: [ADR-0024](docs/adr/0024-public-enquiry.md) (approved 2026-10-31). **All automated tests pass**: the backend full suite, including the database tests; the frontend full suite; the static and migration checks. **Not browser-verified**, and the consent wording is not legally reviewed.

**Implemented (code and tests written):**
- **Institute domains:** `tenant_domains` (migration `0012`): platform-issued `{slug}.mti360.in`, verified by construction, unique hostname, one active address per institute, realm-aware RLS (the public realm reads only active, verified rows). `issue-site` command (audited); the seed issues `konkan` / `coromandel` (`<slug>-<tag>` for tagged copies).
- **Host-only tenant resolution:** `Host`, or the right-most `X-Forwarded-Host` only behind a trusted proxy (`TRUSTED_PROXY_HOPS ≥ 1`); the Next.js proxy rebuilds that header from its own `Host` for `/api/v1/public/*` only. Unknown, inactive, unverified, malformed and closed-institute hosts are the same 404, before the body is read. `tenants.scopes.public_site_transaction` is the single place that gives a public context its resolved tenant.
- **API:** `GET /api/v1/public/enquiry-form`, `POST /api/v1/public/enquiries`. 202 with the same body for stored, repeated and spam-trap enquiries; mandatory versioned consent (`enquiry-2026-10`); email and/or mobile; an open course of the resolved institute; 413 above 16 KiB; per-IP and per-institute Redis limits (429; 503 if Redis is down); duplicate suppression with an advisory lock; cross-site `Origin` is 403.
- **Lead:** `NEW`, `WEBSITE`, institute pool, no owner, no creator (`created_by_membership_id` nullable only for a consented website lead, CHECK), `consent_version` / `consented_at`, the message as a note, `lead.created` audit (realm public, flags only).
- **Outbox and worker:** `outbox_messages` (identifiers-only payload, idempotency key, tenant RLS plus a system-realm policy), committed with the lead; `python -m app.worker` / `pnpm worker`: `SKIP LOCKED` claims, delivery outside transactions, fenced settle, 1–60 minute backoff, `FAILED` after 6 attempts or a permanent failure, stale reclaim, Redis wake-up, logs without recipients.
- **Hosted page:** `/enquiry` on a site host is rewritten to `/sites/<host>/enquiry` (direct `/sites/*` is 404; INC-27 resolved); T18 via `PublicSiteShell`; name, email, phone, course, message, consent, hidden spam trap, accessible validation, confirmation.
- **Documents:** ADR-0024, [docs/legal/enquiry-privacy-notice.md](docs/legal/enquiry-privacy-notice.md) (draft for review, not legal approval), [docs/runbooks/public-enquiry.md](docs/runbooks/public-enquiry.md) (setup, operations, browser checklist E1–E13), INC-27 resolved, INC-52 opened (no UI-SCREENS entry), env templates.

**Database verification (2026-11-01; `mti360_test` only):**
- Before any change: `mti360_test` at `0012` without `uq_outbox_messages_tenant_id_id`; the new tables empty; the development database at `0011` and untouched.
- `0012` was restored to exactly what had been applied, and the key was added by a new revision **`0013`** (`ADD CONSTRAINT … UNIQUE (tenant_id, id)`). `id` is the primary key, so no data can violate it, and no rollback was needed: `alembic upgrade head` (0012 → 0013), then `alembic check` reported no drift.
- **Fixes from the database runs:**
  1. The test harness did not close the enquiry rate-limit and wake-signal Redis clients. With warnings as errors, those unclosed clients turned into errors in later tests. `auth_harness` now closes them.
  2. Two crash-recovery tests claimed with a time before the message was available. They now claim at the current time and run the rescuing worker 10 minutes later.
  3. A mobile-only test matched leads by a random mobile that can repeat across runs. It now uses a unique name.
  4. **`0012` downgrade:** its refusal ("leads without a creator exist") broke the 13 existing migration round-trip tests, because the enquiry tests leave public leads in the shared test database. The downgrade now deletes leads without a creator, with their follow-ups and activities (development data loss, like `0011`). It still refuses when such a lead has an application or is a duplicate target. The impact on `mti360_test` was inspected first: 120 test-created website leads and 125 activities, with no linked application or duplicate.
  5. Frontend: the spam-trap wrapper used a Tailwind arbitrary value, which the design-system guard forbids. It is now `sr-only` inside the `aria-hidden` wrapper.

```text
pytest test_tenant_domains.py, test_public_enquiry_api.py, test_outbox_worker.py,
  test_dev_seed.py (mti360_test, REQUIRE_DATABASE_TESTS=1)
                                              first run: 58 passed, 4 failed, 5 errors (fixes 1-3);
                                              after fixes: 66 passed; plus the new seed site-address
                                              test and test_public_enquiry_schema.py (consent CHECKs,
                                              0012/0013 round trip and refusal): passed
  covers: host resolution; unknown/inactive/malformed/closed hosts 404; X-Forwarded-Host ignored at
  hops 0, right-most only at hops 1; cross-tenant isolation (form, lead, staff view); body tenant_id
  422; another institute's course 422; consent required/outdated; contact rules; spam trap; IP and
  institute rate limits; Redis down 503; duplicate window; 5 concurrent repeats store one lead;
  cross-site Origin 403; 413; lead + outbox atomic (an enqueue failure stores nothing); worker
  sends once; retry with backoff; exhaustion; permanent failure; idempotency key; 4 concurrent
  workers send each message once; crash reclaim with a fenced late result; stale without attempts
  fails; logs without recipients; domain uniqueness, one active, reserved slugs, RLS (public sees
  active only, tenant its own only, only platform/system insert); seed site addresses
Backend migration and schema tests (13 previously failing)  145 passed after fix 4
Backend full suite (uv run --locked --directory backend pytest; mti360_test,
  REQUIRE_DATABASE_TESTS=1, Redis db 1, S3 set)   first run: 1465 passed, 13 failed (fix 4);
                                                  final: 1480 passed, 0 failed, 0 errors, 0 skipped
Backend ruff / ruff format / import contracts / mypy / uv lock --check   pass
alembic heads / check on mti360_test          0013 (single head) / no new upgrade operations
Frontend full suite (pnpm --filter @mti360/frontend test)   first run: 1629 passed, 1 failed
                                                  (fix 5); final: 110 files, 1630 passed
Frontend tsc / eslint / prettier / check:env  pass
Development database and TEST tenant          untouched (counters, counts, audit, revision 0011,
                                              all four tenants identical before and after)
NOT RUN                                       any browser check (E1-E13); next build; the
                                              development database was not migrated (still 0011)
```

**Browser verification (2026-11-01):**
- **E1–E12 pass; E13 (screen reader) not performed.**
- Headless Chromium 1243, driven by Playwright from outside the repository, against a local stack: frontend `:3200` → API `:8200` → the disposable `mti360_seed_verification` database (migrated to `0013`; `konkan.localhost` and `coromandel.localhost` issued with `issue-site`); `PUBLIC_SITE_DOMAIN=localhost` on both sides, `TRUSTED_PROXY_HOPS=1`, Redis db 2, Mailpit, `pnpm worker`.
- Evidence per check (widths, themes, overflow, focus, database rows, Mailpit email): docs/runbooks/public-enquiry.md §3, "Results".
- **Defect found and fixed:** proxy refusals returned an empty 404 (Chromium error page); they now render the not-found page with status 404. Frontend full suite afterwards: 110 files, 1630 passed; tsc, eslint and prettier pass.
- **Open observations:** the not-found page on an institute host is Next.js's unbranded default (no root `not-found.tsx`); the dev-only Next.js badge overlaps content at 390. Not covered: Safari, Firefox, real devices, the production build.
- Development database, TEST tenant, containers, ACRS: untouched (database snapshot identical before and after).

**Branded public 404 (approved and implemented 2026-11-01):**
- **Routing:** on an institute address, every non-page path is rewritten to `/sites/<host>/not-found`, which calls `notFound()` (HTTP 404). Its `not-found.tsx` names the institute only when the API resolves the host (verified, active address) and links to `/enquiry`; otherwise a neutral page with no institute, link or navigation. Never staff or platform navigation. `PublicSiteShell` renders no menu for an empty navigation. No logo exists in the data model.
- **Proxy:** now matches every page path except `/api/*`, Next.js internals and files; `/app` and `/platform` behaviour on the application host is unchanged.
- **Tests:**
  - New `src/app/sites/site-not-found.test.tsx` (10): `publicSiteRead` forwards only the request's host, never a cookie or a client `X-Forwarded-Host`; branded, neutral (404 and API down) and the `notFound()` 404; axe in Light and Dark; site-only navigation.
  - `proxy.test.ts` 33 (+10).
  - Affected frontend files 16, 315 passed.
  - Affected backend tests (public enquiry API, domains, rules, cross-tenant registry, route coverage; no backend change) 105 passed on `mti360_test`.
  - **Full frontend suite: 111 files, 1649 passed**; tsc, eslint, prettier pass.
- **Browser (headless Chromium, local stack on the disposable database, read-only):** 16/16 (docs/runbooks/public-enquiry.md §3).
- **Open (dev only):** React's "script tag" console warning for the root layout's theme pre-paint script when a `notFound()` boundary renders; theme still correct; `/app` RESOURCE-02 and the production build not checked.

**Remaining before `COMPLETED`:**
- E13 with a real screen reader (NVDA or VoiceOver).
- Legal review of the consent wording and privacy notice.
- Migrating a development database to `0013` when you choose (`pnpm db:migrate`; not yet, by decision of 2026-11-01).
- Commit and review.

---

# 10. PHASE 02 — PLATFORM CONTROL PLANE

> **Re-sequenced (L1, 2026-10-08):** follows the Admissions MVP (section 9A), except the thin provisioning UI (02-C).

### 02-6 — Batches (V1)

**Status:** `IN_PROGRESS` — implemented, seeded, automatically tested and **browser-verified on the disposable database; not committed, no CI** (2026-11-20, working tree of `feat/platform-tenant-management`, alongside the uncommitted 02-C, 02-3 and 02-4 work). Decisions: [ADR-0025](docs/adr/0025-batches.md) (payment decision B).

**Implemented**

- **Database (migration `0014`):** `batches`, `batch_allocations`, `batch_activities` (append-only); `admissions.status` accepts `ENROLLED` (no backfill). Composite keys bind an allocation to one admission (admission, student, campus, course) and one batch (batch, course, campus); one `ACTIVE` allocation per admission (partial unique index); capacity 1–500, dates, statuses and the payment-basis / override rules as CHECKs; trigger `batch_allocations_count` counts seats only into `OPEN` batches, never beyond capacity, and makes ended allocations immutable. Tenant RLS; no DELETE for the runtime role; the read-only role reads `batches` only.
- **Permissions:** `batch.read`, `batch.manage`, `batch.allocate` (campus-scoped). Owner, Administrator, Admissions manager: all; Counsellor, Finance manager, Finance officer: read. Registry, role templates and every tenant's system roles (migration) agree.
- **API (`app/modules/batches`):** `GET/POST /batches`, `GET/PATCH /batches/{id}`, `POST /batches/{id}/status`, `GET /batches/{id}/allocations`, `GET /batches/{id}/eligible-admissions`, `POST /batches/{id}/allocations`, `POST /batch-allocations/{id}/transfer`, `POST /batch-allocations/{id}/withdraw`, plus `GET /batches/{id}/activity` and `GET /batch-allocations?student_id=` (Student 360). Row locks in a fixed order; optimistic versions; activity and `domain` audit events on every change (override audited separately; no names or reasons in metadata).
- **Payment gate (decision B):** `PAID` live invoice passes; otherwise an override reason is required and recorded with the invoice state and outstanding amount. Missing or cancelled invoices are not paid.
- **Frontend:** ACA-05 Batches (search; course, campus, status and seat filters; seat utilisation), ACA-07 create/edit (course, campus and code fixed after creation), ACA-06 detail (summary and seats, close/reopen/cancel, allocated students and history tabs, allocate dialog with fee position and override reason, transfer and withdraw dialogs, batch history). Student 360: Batch card (current batch, transfers, withdrawals, override details), Enrolled badge and current batch on admissions, batch entries in the history. Navigation: Academics › Batches requires `batch.read`.

**Verified (automated, 2026-11-20)**

- Backend: 1524 passed (1 skipped: S3 not configured); ruff, format, mypy (332 files) and import contracts clean. New: `test_batches_api.py` (13, incl. last-seat race, one admission into two batches at once, transfer racing withdrawal), `test_batches_schema.py` (8: RLS, privileges, composite keys, one-active index, trigger with application checks bypassed, migration 0014 down/up and `alembic check`), `test_batches_cross_tenant.py` (7, every route registered), `test_batches_domain.py` (17). Updated permission expectations in `test_authz_registry.py`, `test_rbac_schema.py`, `test_session_permissions.py`.
- Frontend: 1671 tests in 112 files at the first session; 1672 after the second (new `batches.test.tsx` 20 incl. axe in Light and Dark; Student 360 batch tests), eslint, Prettier, typecheck and `next build` pass. Run Vitest from PowerShell: under Git Bash the session-provider tests fail falsely (module-path casing), not a code fault.
- Databases: tests ran against `mti360_test` only. The development database stays at `0011`; nothing was reset or deleted.

**Demo seed (2026-11-20, second session)**

- `app/seed_batches.py` + `batches` / `allocations` in `database/seeds/dev.json`: validated against the API's rules before writing (active course, campus, code, capacity, `batch.manage` / `batch.allocate` scope, the admission's course and campus, one allocation per admission, seats incl. transfers, payment decision B, no cancelled batch with students), then written through the real tables and seat-count trigger with the API's history (activity, versions, `ENROLLED`/`ADMITTED`). Tagged copies rewrite every actor email; an untagged rerun is refused.
- Konkan: an open batch with seats (paid student), a **full** open batch (two overrides: part paid; no invoice), a **closed** batch with a student, a **transfer** between two GP Rating batches; two admitted students left unallocated for a live demo. Coromandel: one open batch with an override.
- Tests: `tests/unit/test_dev_seed_batches_contract.py` (20: demo coverage, 17 refusals, withdrawal and cancelled-empty cases), `tests/integration/test_dev_seed_batches.py` (3: consistency and invariants; works through the API with roles, campus scope, the full batch and tenant isolation; rerun refused, earlier copy untouched).
- `mti360_seed_verification`: migrated `0013 -> 0014`; `seed --tag batches1` loaded; reruns refused (exit 2) with no count changed; earlier copies (untagged, `demo2`) unchanged.

**Browser verification (2026-11-20, headless Chromium 1243 via Playwright outside the repository; frontend `:3200` -> API `:8200` -> `mti360_seed_verification`; evidence outside the repository: `D:\workspace\mti360-verification-evidence\2026-11-20-phase-02-6\` — 81 screenshots, `results.json`, the Playwright script, `backend-pytest.log`)** — details in docs/runbooks/demo.md §8.

- Workflow as the admissions manager (11 checks): ACA-07 validation, create, edit; allocation with payment override and refresh without reload; full capacity (UI and API 422 `batch_full`); capacity below allocations; close and reopen; transfer; withdrawal; Student 360 history; audit events — all pass.
- 64 cells (ACA-05, ACA-06, ACA-07, Student 360 x 390/768/1024/1440 x Light, Dark, System on OS dark and OS light): all pass (200, theme applied, no page-content overflow, heading, no console errors). Touch targets at 390 pass.
- Roles and scope: Mumbai counsellor and finance officer read-only and Mumbai-only; Ratnagiri-only administrator Ratnagiri-only; Coromandel owner isolated from Konkan — all pass.

**Second-session regression:** backend 1547 passed, 1 skipped (ruff, format, mypy 335 files, import contracts clean); a first full run failed `test_permission_codes_are_written_only_in_permissions_modules` (literal codes in `seed_batches.py`, fixed) and had one setup error in `test_batches_schema.py` that did not reproduce alone or in the next full run. Frontend 1672 passed (PowerShell), eslint, Prettier, typecheck, `next build` pass.

**Defects found in the browser and fixed:** hydration error on ACA-05/ACA-06 (`<div>` inside the mobile card's `<p>`; regression test added), stretched payment badges, 32 px Transfer/Withdraw buttons at 390.

**Open**

1. Commit and review (nothing committed), CI run, migration of the development database to `0014` (needs approval).
2. **Fixed in the release-readiness review (2026-11-20):** the shell header no longer overflows at tablet widths (`AppHeader` utilities may shrink so the institute name truncates; `CommandSearch` uses its icon form below desktop); the mobile payment badge reads "Fee override" and fits; read-only roles get no Actions column; the ACA-06 summary seat label wraps (it caused 39 px document overflow at 1024). Browser re-check: 124/128 cells (8 tenant pages x 390/768/1024/1440 x Light, Dark, System-dark, System-light) with no document or header overflow; the 4 remaining cells are 02-5 fee badges ("Partly paid", "Overdue") truncating on Student 360 at 1024 (Finance component, not changed). Frontend 1672 passed; build passes. Explained, not defects: the `/login` "404" was the browser's `/favicon.ico` request (the app has no icon asset; `/login` returns 200); the ACRS stack was recreated/restarted by its own compose (restart count 0, exit 0, no OOM), not by this work.
3. Known limits: ACA-06 shows the first 100 active and 100 ended allocations; no BatchCard component; screen-reader pass not done.

**UI consistency pass (2026-11-20/21, uncommitted):** shared-component fixes behind the list-screen misalignment. `FilterBar` is one toolbar section (search row with Clear/Apply; filters in a 2/3-column grid; compact "Filters (n)" drawer button beside the search on mobile; optional `quickFilters` row, used by Leads); `Select` shows only the selected text (the option's check-mark box had pushed the value below centre); `Tabs` no longer scrolls vertically (the scrollbar artifact); `DataTable` columns gain `noWrap` (identifiers no longer break at hyphens), used by Batches, Courses, Applications, Invoices, Payments, Students; the Leads contact cell no longer breaks phone numbers; the Tenants list's filter-width workaround is removed. Frontend 1673 passed; lint, Prettier, typecheck and build pass. Browser before/after (Leads, Leads board, Applications, Courses, Batches, Student 360, Invoices x 390/768/1024/1440 x Light, Dark, System-light, System-dark: 112 views) verified the FilterBar, Select, Tabs and Leads fixes; the `noWrap` columns and the Tenants change are covered by unit tests but not yet browser-checked (Docker Desktop was stopped). Evidence: `D:\workspace\mti360-verification-evidence\2026-11-20-phase-02-6\ui-consistency`.

**Student 360 fee badges (2026-11-21):** fee invoice rows sit side by side only from `large`; below it the details keep the full width, so "Partly paid" and "Overdue" are no longer squeezed (test added).

**Browser checks pending (no safe browser session: Docker Desktop is stopped and was not started):** DataTable `noWrap` identifiers (Batches, Courses, Applications, Invoices, Payments, Students); the Platform Tenants filter toolbar; the Student 360 fee-badge layout at 390/768/1024/1440; a smoke check of the app on Next.js 16.4.6, including a document download through the proxy without `Content-Length`. All are covered by unit tests only until then.
4. `next build` / `next dev` intermittently stop on a Next.js security advisory (dependency upgrade outside this slice).

**PR #40 review remediation (2026-11-21, uncommitted; migration head `0015`)**

- **Migration `0015`** (`0015_batch_allocation_evidence.py`, `down_revision = "0014"`): replaces the body of `batch_allocations_count` only (same trigger, SECURITY INVOKER, RLS and grants). Every column written at creation (`id`, tenant, batch, course, campus, admission, student, payment basis, override reason / invoice state / outstanding, `transferred_from_id`, `allocated_at`, `allocated_by_membership_id`, `created_at`) is immutable while `ACTIVE` and after; a row is inserted `ACTIVE` only; the end details are written only by `ACTIVE` → `ENDED`, after which nothing changes (`MT015`). The downgrade restores the `0014` body exactly (checked programmatically). A new revision, not an edit of `0014`, because `0014` is applied to `mti360_test` and `mti360_seed_verification` (precedent: `0013`). No data changes. ADR-0025 updated.
- **Public enquiry (02-4):** the retention period belongs to the consent version (`CONSENT_RETENTION_MONTHS = 12` next to `CONSENT_VERSION`); `ENQUIRY_RETENTION_MONTHS` must equal it or the API refuses to start; a unit test pins each version's exact consent text, privacy notice and period. No deletion job was added. ADR-0024 (decision 5 amended), the privacy-notice draft and the runbook state that **public enquiry must not be enabled in production** until the legal review and the retention workflow are complete. The enquiry page no longer claims a confirmation email was sent ("We'll also try to send…; if it doesn't arrive, your enquiry has still been received").
- **Verified (2026-11-21):** backend unit 840 passed (new: `test_batch_allocation_evidence.py` 2, consent/retention 2); full backend run 910 passed, 645 skipped; frontend 1675 passed (enquiry 15); ruff, format, mypy, import contracts, eslint, Prettier, typecheck and `next build` pass; `alembic heads` = `0015`.
- **Database tests — local:** PostgreSQL was not running (Docker Desktop stopped and deliberately not started), so every database test was skipped locally (910 passed, 645 skipped).
- **Database tests — CI (2026-12-12, commit `1fcfd03`, [CI run 48979454283](https://github.com/Lucky2Learn/MTI360/actions/runs/48979454283)):** all jobs passed, including the backend job against a fresh PostgreSQL and Redis with `REQUIRE_DATABASE_TESTS=1` (a skipped database test fails that job). The three new trigger tests and the `0014` round trip (down to `0013` and up to head, through `0015`) therefore ran and passed in CI. CodeQL passed.
- **Audit workflow on `1fcfd03` failed** (pip-audit passed; `pnpm audit` failed on advisories published after the last green run): cross-spawn 7.0.6 via eslint (GHSA-ghv9-86vm-4v8m critical, GHSA-m6qr-m48x-3xhh and GHSA-w3gc-668g-rf8f high; command and argument injection on Windows; development tooling only) and minimatch 11.0.8 via the typescript-estree override (GHSA-3924-r96c-gp9w, low). Fix prepared, not committed: cross-spawn 7.1.2 (within eslint's `^7.0.6`, no override) and the override floor raised to `^11.0.10`; local `pnpm audit` clean.
- Databases: no local database migrated or touched; the development database stays at `0011`; `mti360_test` and `mti360_seed_verification` stay at `0014`.

## Phase Status

```text
NOT_STARTED
```

## Phase Completion

```text
0 / 23 tasks
```

| Task | Description | Status |
|---|---|---|
| T02-01 | Platform Shell | `NOT_STARTED` |
| T02-02 | Platform Login | `NOT_STARTED` |
| T02-03 | Platform Dashboard | `NOT_STARTED` |
| T02-04 | Tenant Management | `IN_PROGRESS`. The 02-C minimal slice (PLAT-04/05/06) is built (Phases 1–2 and the final gate below; core browser journey verified). Its responsive, theme, edge-state and expired-MFA browser checks are pending. Not started: the PLAT-04 Plan/Users columns, the full PLAT-05 Tenant 360, and PLAT-07 … PLAT-10 |
| T02-05 | Tenant Lifecycle | `NOT_STARTED` |
| T02-06 | Plans & Pricing | `NOT_STARTED` |
| T02-07 | Subscription Management | `NOT_STARTED` |
| T02-08 | Usage Metering | `NOT_STARTED` |
| T02-09 | Communication Providers | `NOT_STARTED` |
| T02-10 | Platform AI | `NOT_STARTED` |
| T02-11 | Platform Integrations | `NOT_STARTED` |
| T02-12 | Provisioning Engine | `NOT_STARTED` |
| T02-13 | Background Jobs | `NOT_STARTED` |
| T02-14 | Platform Health | `NOT_STARTED` |
| T02-15 | Support | `NOT_STARTED` |
| T02-16 | Platform Notifications | `NOT_STARTED` |
| T02-17 | Feature Flags | `NOT_STARTED` |
| T02-18 | Platform Settings | `NOT_STARTED` |
| T02-19 | Platform Security | `NOT_STARTED` |
| T02-20 | Platform Analytics | `NOT_STARTED` |
| T02-21 | Platform Credentials | `NOT_STARTED` |
| T02-22 | Platform Branding / Domains | `NOT_STARTED` |
| T02-23 | Platform Administrators | `NOT_STARTED` |

**T02-04 Phase 1: Platform Tenants UI (2026-10-25, branch `feat/platform-tenant-management`, from `921460d`, not committed):**

- **Already implemented (T01-07, unchanged):** the platform tenant API `/api/v1/platform/tenants`:
  - list with `q`, `status`, `sort` (`name`, `status`, `created_at`), `limit` and `offset`;
  - detail with the owner only;
  - provisioning (TRIAL, primary campus, system roles, owner invitation);
  - suspend and reactivate (step-up, reason, version);
  - resending the owner invitation.

  Each route has one `require_permission`, and the service authorizes again. `tenant.*` is held by `SUPER_ADMIN` only, and a tenant session gets 401 (realm guard). Before this task the Tenants navigation item rendered `ExperiencePlaceholder`.
- **Added (frontend):**
  - `/platform/tenants` (PLAT-04): search, status filter, sort, pagination and the empty / filtered-empty / error / denied states.
  - `/platform/tenants/[tenantId]` (PLAT-05, partial): status, dates and the administrator.
  - `/platform/tenants/new` (PLAT-06): the provisioning form, with client validation that mirrors the API, mapping of 422 and 409 to fixed copy, and the CSRF token through the platform session.
  - Supporting code: `platformApiRead` (platform cookie only; it shares one read implementation with `tenantApiRead`), `platformPageAccess` / `settlePlatform`, and `features/tenants`.
- **Tests:**
  - 25 page tests: the gate order, permission and not role name, every state, URL → API mapping, detail, form validation and errors, axe in Light/Dark.
  - 5 `platformApiRead` tests.
  - 1 backend integration test for list pagination and sort.
- **Not in Phase 1:** suspend/reactivate and resend-invitation UI; subscription and trial dates (the data model has none; status only).
- **Known (shared, not changed here):** `DataTable` renders its empty state as an `h3` directly under the page `h1` (axe heading-order); Courses and Leads have the same.
- **Checks:**

```text
Frontend vitest (--maxWorkers=3)              106 files, 1475 tests passed
                                              (a default run first crashed on worker memory: environment, not a test)
Frontend prettier, eslint, tsc, next build    pass (3 new dynamic routes)
Backend tenant API + realm guards             26 passed against mti360_test (REQUIRE_DATABASE_TESTS=1)
Backend pytest (no database)                  806 passed, 527 skipped
Backend ruff, ruff format, mypy, import-linter    pass
Live (anonymous)                              /platform/tenants* → 307 platform session ended; API 401
Not run                                       a signed-in browser journey: no platform administrator exists in
                                              the development database (none was created)
```

**T02-04 Phase 2: tenant list fixes and tenant actions (2026-10-25, same branch, not committed):**

- **Verified working (no change):**
  - Backend: all six tenant routes (documented in `/openapi.json`); one permission per route plus the service check; step-up on suspend and reactivate; reason and version; the realm guard.
  - Frontend: list / detail / create page gates, states, validation and error mapping (the Phase 1 tests).
- **Defects fixed (list, PLAT-04):**
  - An unknown `sort` in the URL (`status`, `owner`) was dropped for the API but drawn as "Created ↑", while the data was newest first. The indicator now reads the same `tenantSort` as the API query.
  - A page past the end (stale link: `offset` ≥ total) showed "No tenants yet" next to "3 tenants". It now shows "No tenants on this page" with "Go to the first page".
  - An offset that was not a multiple of 25 showed the wrong page number. It is now aligned to the start of its page.
  - The create success toast said the invitation "was sent". The API emails after its 202/201 answer (D10), so the toast now says it "is being emailed".
- **Added (frontend, PLAT-05):** `features/tenants/TenantActions.tsx`.
  - **Suspend / Reactivate:**
    - Offered by permission and by status, mirroring D15 (UX only; the API answers 409 otherwise).
    - Confirmation through the finance `ReasonDialog`, with a required reason (≤ 500) and the loaded version.
    - `403 STEP_UP_REQUIRED` → PAUTH-07 through the session provider, with exactly one resend. Cancel or failure → "wasn't suspended/reactivated"; 409 → no success, and the page re-reads.
    - Success → toast and re-read, only after the API answers.
  - **Resend invitation:**
    - Shown while the owner is `INVITED`, with `tenant.create`.
    - `AlertDialog` confirmation; on 202 → "A new invitation was issued … is being emailed".
    - 409 → "wasn't resent" and a re-read; any other failure → an error toast, never success.
- **Tests:**
  - Frontend: 23 new tenant page tests (48 in total). They cover the list defects, the action gating, the step-up resend, cancel, 409, 422 / denial, reactivate, and resend 202 / 409 / 500. Toasts are cleared between tests.
  - Backend: 4 new integration tests (18 in total):
    - every route refuses a platform user without `tenant.*` (403, nothing changed, no email);
    - `TenantAdmin` refuses without the route dependency, and refuses a tenant-realm context;
    - reactivation needs step-up;
    - a failed invitation email still returns 202 and is logged without the address or token.
- **Step-up investigation (signed-in browser test, 2026-10-25):**
  - **Observed:** AMET suspend and reactivate succeeded without an authenticator prompt.
  - **Cause:** expected behaviour. D6-5 / D7-4 / ADR-0017 §4: step-up is needed only when the session's last MFA verification (sign-in or step-up) is older than 10 minutes (`authorize()` → `require_fresh_mfa`). A read-only audit trace shows the actions at 6 min 21 s and 7 min 45 s after verification, with no `authz.step_up_required`.
  - No code change.
  - **Tests added:**
    - backend (19 tenant API tests): the pending session gets 401; fresh needs no code; stale gets 403; a wrong code gives 422 and is still refused; a valid step-up lets the action succeed once;
    - frontend (50 tenant page tests): fresh = one request and no prompt; a repeated STEP_UP_REQUIRED gives an error and no success.
- **Gaps:**
  - Invitation delivery is not reported to the UI (by design, D10): a failed email is only logged. A delivery status needs a new decision (ADR) and is not invented here.
  - `ReasonDialog` lives in `features/finance` and is imported by tenants; moving it to `features/shared` is a small follow-up.
  - Subscription and trial dates: still none in the data model.
- **Checks:**

```text
Frontend tenant pages + platformApiRead       59 passed (48 page, 11 read)
Frontend vitest (--maxWorkers=3)              106 files, 1497 passed, 1 failed → fixed: the design-system
                                              guard matched the word "transition" in a new comment
                                              (reworded; guard 24/24 passed after)
Frontend prettier, eslint, tsc, next build    pass
Backend tenant API                            18 passed against mti360_test (REQUIRE_DATABASE_TESTS=1)
Backend pytest (full, mti360_test)            1336 passed, 1 skipped (S3 not configured)
Backend ruff, ruff format, mypy, import-linter    pass
Live (anonymous)                              API 401 for list and suspend; tenant routes in /openapi.json
Not run                                       a signed-in browser journey (no browser tool in this session;
                                              sign-in needs the administrator's TOTP). The native dev server
                                              on :3100 stopped responding during the full vitest run and was
                                              not restarted here.
```

**T02-04 final quality gate (2026-10-25, same branch, not committed):**

- **Signed-in browser journey (run by the user, Platform Admin, native dev servers):**
  - sign-in with MFA;
  - the tenant list showing the existing tenants;
  - creating the test tenant AMET and opening its detail page;
  - Resend invitation → the success toast saying the email is being sent;
  - suspending AMET with a reason, then reactivating it. There was no authenticator prompt because the session was inside the 10-minute window (D6-5; see the step-up investigation above).
- **Not verified:**
  - **Email delivery.** Only the API's acceptance of the resend request (202) was observed. Whether the invitation reached the inbox (SMTP / mail catcher) was not checked.
  - **The step-up prompt in a real browser** (an action more than 10 minutes after the last verification). It is covered by automated frontend and backend tests only.
  - **Browser checks of Mobile / Tablet / Large Desktop and of Dark / System themes** on the tenant pages. Automated axe in Light and Dark covers the list, detail, form and dialogs, but no viewport or theme was checked in a browser.
  - The past-the-end page, filtered-empty and error states were checked only in tests, not in the browser.
- **Checks:**

```text
Frontend vitest (full, --maxWorkers=2)        106 files, 1500 passed, 0 failed (design-system guard included)
Frontend prettier, eslint (0 warnings), tsc   pass
Frontend next build                           pass (/platform/tenants, /[tenantId], /new)
Backend tenant, platform auth/users/security,
  authorization, tenancy isolation, security,
  authz engine/registry, tenancy domain       217 passed against mti360_test (REQUIRE_DATABASE_TESTS=1)
Backend ruff, ruff format, mypy, import-linter    pass
Repository guards                             uv lock --check, check:env pass; marketing website unchanged
Dev server :3100                              stayed up through the full suite and the build this time
```

- **Review readiness check (2026-10-25):**
  - **Scope.** TASKS.md T02-04 lists PLAT-04 … PLAT-10: tenant 360, onboarding, status, usage, health and support access. What is built is the 02-C minimal slice (PHASE-02-MASTER-READINESS §22: "PLAT-04/05/06 minimal (list, summary, create with owner invite; step-up)"). PLAT-07 Onboarding, PLAT-08 Status, PLAT-09 Usage & Health and PLAT-10 Support Access are **not implemented**. PLAT-04 columns Plan and Users are not shown (no data model). T02-04 therefore stays `IN_PROGRESS`. The minimal slice can be reviewed as 02-C (platform part) once the browser checks below pass.
  - **Scope decision (approved by the user, 2026-10-25; documentation only):**
    - 02-C is tracked in two parts: platform (this branch) and tenant (ADMIN-05/06/07 UI, `NOT_STARTED`; INC-50).
    - TASKS.md T02-04 records what was delivered and what remains, and keeps its original list.
    - T02-04 stays `IN_PROGRESS`. The platform part moves to `READY_FOR_REVIEW` only after the browser evidence is recorded.
  - **Invitation email (verified):** reached the local Mailpit catcher (UI http://localhost:18025).
    - Two "You're invited to administer AMET on MTI 360" messages: 14:34:46 UTC (provisioning) and 14:36:42 UTC (resend).
    - Both carry an accept-invitation link, and the resend carries a new token (compared by hash; read-only).
    - Mailpit captures mail and does not forward it, so delivery to a real inbox is not verified (no real provider is configured locally).
  - **Edge states (automated, 12 tests passed):** filtered empty / no search match, page past the end, list and detail read errors, access denied (no `tenant.read` / `tenant.create`, API 403), ended session, and failed actions.
    - In a browser, only the no-match search and the past-the-end URL can be checked safely.
    - Error and denied states would need a stopped API or a second platform account; neither was done.
  - **Pending (no browser tool available to Claude; checklist given to the user):**
    - phone (390), tablet (768), desktop (1024) and large (1440) widths;
    - Light, Dark and System themes;
    - the step-up prompt more than 10 minutes after the last MFA verification.
- **Status:** `IN_PROGRESS`. All automated checks pass and the main journey works in a browser. The outstanding browser checks above (responsive and theme; the step-up prompt) and an invitation delivery check remain before `READY_FOR_REVIEW` (CLAUDE.md §57).

---

# 11. PHASE 03 — TENANT FOUNDATION

## Phase Status

```text
IN_PROGRESS (through the 02-C tenant part only; see T03-03, T03-04, T03-05)
```

## Phase Completion

```text
0 / 11 tasks COMPLETED; 3 IN_PROGRESS (T03-03, T03-04, T03-05)
```

| Task | Description | Status |
|---|---|---|
| T03-01 | Tenant Shell | `NOT_STARTED` |
| T03-02 | Institute Profile | `NOT_STARTED` |
| T03-03 | Campus Management | `IN_PROGRESS` (02-C tenant part, Slice 3: ADMIN-03/04 implemented over the T01-08 API, uncommitted; automated tests pass; browser checks pending; archiving not built, INC-40; see below) |
| T03-04 | Tenant Users | `IN_PROGRESS` (02-C tenant part, Slice 1: ADMIN-05/06 implemented, uncommitted; automated tests pass; browser checks and the invite → accept journey pending; see below) |
| T03-05 | Tenant Roles | `IN_PROGRESS` (02-C tenant part, Slice 2: ADMIN-07 read-only, uncommitted; automated tests pass; browser checks pending; creating, editing and deleting custom roles not built; see below) |
| T03-06 | Tenant Integrations | `NOT_STARTED` |
| T03-07 | Tenant AI Configuration | `NOT_STARTED` |
| T03-08 | Notifications | `NOT_STARTED` |
| T03-09 | Tenant Billing | `NOT_STARTED` |
| T03-10 | Tenant Audit | `NOT_STARTED` |
| T03-11 | Tenant Settings | `NOT_STARTED` |

## T03-04 — Tenant Users (02-C tenant part, Slice 1; 2026-10-26)

- **Branch:** `feat/platform-tenant-management` (uncommitted, on top of the platform part). Screen numbering follows UI-SCREENS.md (INC-50).
- **Built (frontend only; T01-08 API unchanged):**
  - **ADMIN-05 Users** (`/app/administration/users`, `member.read`):
    - search, status filter, sort and paging in the URL;
    - status shown as text;
    - the signed-in person's own row marked "You";
    - empty, filtered-empty, past-the-end, error and access-denied states.
  - **Invite member** dialog (`member.invite`):
    - email and name;
    - initial roles, offered only with `role.assign` and `role.read`; roles holding access the caller lacks are shown disabled (a no-escalation hint);
    - campus access: all campuses, or a selection from `GET /campuses`;
    - different confirmation copy for a new and an existing account;
    - `409` / `403` / `422` shown inside the dialog, never as success.
  - **ADMIN-06 User Detail** (`/app/administration/users/[memberId]`):
    - membership, roles and campus access (campuses outside the caller's access are counted, not named);
    - status actions offered only in the statuses the API accepts, each confirmed first: resend invitation, re-invite, reinstate, suspend, remove;
    - add a role and remove a role;
    - versioned campus-access editing.
  - **Own membership:** the UI hides suspension, removal, campus changes and role removal on it (D8-4). The email match is a UX hint only; the API refuses these actions with `403` regardless.
- **Error handling:** every member `409` has the same code and the UI never shows server messages, so each action names the reasons that apply to it (for example: changed in the meantime, or the last active owner). The page then re-renders from the server.
- **Verification (2026-10-26):**

```text
Frontend Users tests (users.test.tsx)        32 passed (gates, states, invite, roles, campuses,
                                             status actions, self-protection, 403/409/422,
                                             axe Light and Dark); mocked API only, no email sent
Frontend full suite                          107 files, 1532 tests passed
Frontend lint / typecheck / prettier         pass
Frontend build (next build)                  pass (both routes compiled)
Backend members, roles/campuses, authz API   38 passed (mti360_test database; no code change)
Backend security + unit                      781 passed
Not run                                      any real-browser check (no browser tool in this session)
```

- **Pending before `READY_FOR_REVIEW`:**
  - browser checks at 390 / 768 / 1024 / 1440, in Light, Dark and System;
  - the invite → accept → roles/campuses journey with a real owner account (invitation via Mailpit).
- **Slice 2 — ADMIN-07 Roles & Permissions (read-only; frontend only; T01-08 API unchanged; uncommitted):**
  - **Roles list** (`/app/administration/roles`, `role.read`; `GET /roles`): name and description, system/custom type (text, with a lock icon for system roles), member count, permission count (from tablet); cards below tablet; empty, error (with reference) and access-denied states. No paging or filters: the API returns every role at once.
  - **Role detail** (`/app/administration/roles/[roleId]`, `role.read`; `GET /roles/{id}` and `GET /permissions` in parallel): type, description, member and permission counts; the permission catalogue grouped by the API's `module` slug, each permission shown by its API description, code and scope (Institute-wide / Per campus) and marked "Granted" (badge) or "Not granted" (text); per-module "n of m granted". A held code missing from the catalogue is listed by code; if the catalogue read fails, the role's codes are listed with a warning and reference. Another institute's role or a malformed ID is RESOURCE-02.
  - **Links:** list → detail; detail → Users (with `member.read`); User Detail role names → role detail (with `role.read`).
  - **Not built:** creating, editing or deleting custom roles (future work; the API exists). UI-SCREENS.md lists ADMIN-07 as template T15 (Settings), which does not exist yet; the list uses T02 Data List and the detail T03 Detail.
  - **API limits:** module headings are the backend module slug humanised (e.g. `identity` → "Identity"; there is no display-name field). `GET /members` has no role filter, so "View users" opens the whole Users list.
- **Verification, Slice 2 (2026-10-27):**

```text
Frontend Roles tests (roles.test.tsx)        19 passed (gates, unauthenticated, loading boundary,
                                             empty, error, denied, not-found, system/custom,
                                             member counts, grouping, granted/ungranted,
                                             catalogue failure, mobile cards, User Detail links,
                                             axe Light and Dark); mocked API only
Frontend Users tests (regression)            32 passed
Frontend full suite                          108 files, 1551 tests passed
Frontend lint / typecheck / prettier         pass
Frontend build (next build)                  pass
Backend roles/campuses, members, authz,
  permission sync, session permissions       48 passed (mti360_test database; no code change)
Not run                                      any real-browser check; backend security + unit suites
```

- **Pending before `READY_FOR_REVIEW` (Slice 2):** browser checks of both Roles pages at 390 / 768 / 1024 / 1440, in Light, Dark and System, with a real owner account.
- **Slice 3 — ADMIN-03 Campuses and ADMIN-04 Campus Detail (frontend only; T01-08 API unchanged; uncommitted):**
  - **Campuses list** (`/app/administration/campuses`, `campus.read`; `GET /campuses`): the caller's own campuses as the API returns them (D-B1), by name: name (link), code, added (from tablet), last changed (from desktop); cards below tablet; empty (with or without Add campus), error (with reference) and access-denied states. No paging or filters: the API returns every campus at once.
  - **Add campus** (`campus.create`; `POST /campuses`): name (1–200, collapsed whitespace) and code (typed as uppercase; 1–32 letters, digits or hyphens, starting with a letter or digit; "can't be changed later"), checked in the browser as the API checks them; `409` → "Another campus already uses this code." on the code field (dialog stays open); `422` → field errors; `403` → an alert in the dialog; never a success toast for a refusal.
  - **Campus detail** (`/app/administration/campuses/[campusId]`, `campus.read`; `GET /campuses/{id}`): name, code (marked permanent), added and last changed. A campus of another institute, outside the caller's campuses, or a malformed ID is RESOURCE-02.
  - **Rename** (`campus.update`; `PATCH /campuses/{id}` with `version`): name only, no code field; `409` → a warning and the latest data; `404` → "no longer available" and the page re-renders (not found); `403` and `422` → shown in the dialog.
  - **Not built:** archiving or deleting campuses (INC-40, out of scope); campus status, address or members (not in the API).
- **Verification, Slice 3 (2026-10-27):**

```text
Frontend Campuses tests (campuses.test.tsx)  24 passed (gates, unauthenticated, loading boundary,
                                             empty with/without campus.create, error, denied,
                                             not-found, add validation, uppercase code, 409/422/403
                                             on add, rename with version, no code field, 409/404/
                                             403/422 on rename, mobile cards, axe Light and Dark);
                                             mocked API only, no campus created
Frontend full suite                          109 files, 1575 tests passed
Frontend lint / typecheck / prettier         pass
Frontend build (next build)                  pass (campuses routes compiled)
Backend roles/campuses, members, authz,
  tenancy isolation, tenant-admin schema,
  tenant-admin boundaries, cross-tenant
  registry                                   81 passed (mti360_test database; no code change)
Not run                                      any real-browser check
```

- **Test hardening, Slice 3 (2026-10-30; tests only, no production code change, no defect found):**

```text
Backend campus API (test_tenant_roles_campuses_api.py)   11 passed (7 → 11): rename outside the
                                             member's campuses → 404 (row unchanged, no audit);
                                             rename without campus.update → 403; rename 422 for
                                             blank / whitespace name, missing / zero version and
                                             an extra code field (INC-41); campus.updated audit
                                             event on rename (tenant, target, metadata); duplicate
                                             codes in any case or spacing → 409 with no audit,
                                             another institute's code accepted (normalized)
Frontend Campuses tests (campuses.test.tsx)  32 passed (24 → 32): empty Add form (both errors,
                                             focus on Campus name, no request); "-KOC" with empty
                                             name (no request); blank rename (focus, no request);
                                             Cancel and Escape close Add and Rename, focus returns
                                             to the opening button, no request; breadcrumb and
                                             added / last-changed dates
Backend full suite                           1341 passed, 1 skipped (S3 not configured; mti360_test)
Backend ruff / import contracts / mypy       pass
Frontend full suite                          109 files, 1584 tests passed
Frontend eslint / prettier / tsc             pass (changed test file; tsc whole project)
Not run                                      any real-browser check; ADMIN-03/04 not browser-verified
```

- **ADR-0023 membership security, ADMIN-05/06 (2026-10-30; backend + frontend; uncommitted; not browser-verified):**
  - **Owner all-campus invariant:** a membership holding the Institute owner role always has `campus_scope = ALL`. Refused with `422` `VALIDATION_ERROR`, detail code `owner_requires_all_campuses`: limiting an owner's campuses (`field = campus_scope`; self-protection `403` stays first), giving the owner role to a campus-limited member (`field = role_id`; the no-escalation `403` stays first; never widened silently), and inviting an owner with selected campuses (`field = campus_scope`; nothing is left behind). The development seed refuses a campus-limited owner.
  - **Owner counting and concurrency:** only `ACTIVE` owners with all campuses count for the last-owner rule. Campus limiting and owner-role assignment both take the per-tenant owner advisory lock before checking.
  - **Re-invitation:** removes every previous role in the same transaction (`access.repository.unassign_all`, `access.service.clear_roles`; not `remove_role`). The response lists no roles, campus scope is kept, and `member.reinvited` records `roles_cleared`, `cleared_role_ids` and `cleared_role_names`. A stale version or disabled account rolls back and keeps the roles. Reinstatement still keeps roles.
  - **API addition:** `is_owner` on `RoleOut`, `MemberRoleOut` and `MemberOut` (additive; requests unchanged), so the UI never compares role names or inspects role lists.
  - **UI:** campus access disables "Selected campuses" for an owner and says why; the invite form refuses Institute owner with selected campuses (no request sent) and shows the API error at the campus access field; Institute owner is not offered to a campus-limited member, with the reason; the re-invite confirmation says previous roles are removed.
  - **No migration, no data change.** Documentation: ADR-0023 (supersedes ADR-0019 §10.3 in part and §10.4), ADR-0019 marked, INC-51 resolved, docs/README ADR index, TASKS.md T03-04.

```text
Backend ADR-0023 tests (test_members_owner_scope_api.py)  13 passed (new): last and non-last owner
                                             can't be limited; self-protection first; non-owners can
                                             be limited; owner role needs all campuses (403 first);
                                             owner invitation with selected campuses leaves nothing;
                                             limited owners don't count; 3 concurrent races never
                                             leave a limited owner; re-invitation clears roles
                                             (database, response, audit, acceptance → ACTIVE with no
                                             roles); Administrator re-invites a removed owner without
                                             the owner role; stale/disabled refusals keep roles;
                                             reinstatement keeps roles; another institute's member 404
Backend seed contract (test_dev_seed_contract.py)  43 passed (2 new: limited owner refused, limited
                                             Administrator accepted)
Backend full suite                           1355 passed, 1 skipped (S3), 1 error: argon2 HashingError
                                             in a test fixture while the frontend suite ran
                                             concurrently; that file rerun alone: 22 passed
Backend ruff / ruff format / import contracts / mypy   pass
Frontend Users tests (users.test.tsx)        39 passed (7 new, 1 updated for ADR-0023)
Frontend full suite                          109 files, 1591 tests passed
Frontend tsc / eslint / prettier             pass
Not run                                      any real-browser check; next build
```

- **ADR-0023 close-out verification (2026-10-31; verification only, no code change): implementation-complete.** Each suite ran on its own; the Argon2 `HashingError` above did not reproduce (it is raised only when libargon2 cannot allocate memory or start a thread; the test hasher uses 8 KiB, so the cause was most likely the frontend suite running in parallel; the original traceback was not kept).

```text
Backend full suite (uv run --locked --directory backend pytest; mti360_test,
  REQUIRE_DATABASE_TESTS=1, TEST_REDIS_URL db 1, TEST_S3_* set)   1357 passed, 0 failed, 0 errors, 0 skipped
Backend focused security suite (ADR-0023 owner scope, members and
  invitations, roles/campuses, access service, authorization API, tenancy
  isolation, cross-tenant admissions/courses-leads/finance, platform tenants,
  tenant audit, tests/security, authz engine/registry, seed contract and seed)  325 passed
  incl. concurrency: limiting + making owner at once; two owners removing each other
Frontend full suite                          109 files, 1591 tests passed
Ruff / Ruff format / import contracts / mypy  pass
ESLint / TypeScript / Prettier                pass
Development database                          untouched (row-write counters, row counts, audit
                                             events and alembic revision identical before/after)
Production database                           no change (none exists; no data change in this work)
Not run                                       browser verification; next build; the two ADR-0023
                                             data checks below (approval pending)
```

- **ADR-0023 data checks (read-only, prepared, NOT run; need approval; run as the database owner because RLS hides other tenants):**

```sql
-- 1. Institute owners with selected campuses (any status).
SELECT m.tenant_id, m.id AS membership_id, m.status, m.campus_scope
FROM tenant_memberships m
JOIN membership_roles mr ON mr.tenant_id = m.tenant_id AND mr.membership_id = m.id
JOIN roles r ON r.tenant_id = mr.tenant_id AND r.id = mr.role_id
WHERE r.is_system AND r.template_code = 'INSTITUTE_OWNER' AND m.campus_scope = 'SELECTED'
ORDER BY m.tenant_id, m.id;

-- 2. Pending (INVITED) re-invited memberships that still hold roles (re-invited before ADR-0023).
SELECT m.tenant_id, m.id AS membership_id, count(DISTINCT mr.role_id) AS roles_held,
       max(a.created_at) AS last_reinvited_at
FROM tenant_memberships m
JOIN audit_events a ON a.tenant_id = m.tenant_id AND a.event_type = 'member.reinvited'
                   AND a.target_type = 'tenant_membership' AND a.target_id = m.id
JOIN membership_roles mr ON mr.tenant_id = m.tenant_id AND mr.membership_id = m.id
WHERE m.status = 'INVITED'
GROUP BY m.tenant_id, m.id
ORDER BY m.tenant_id, m.id;
```

  Handling: any row is reviewed with the institute and changed only with approval, through the API as an administrator (check 1: change the campus access to all campuses, or remove the owner role while another all-campus owner remains; check 2: remove the roles, or remove and re-invite the member). No cleanup SQL is prepared.

- **Pending before `READY_FOR_REVIEW` (all of 02-C tenant part):** browser checks of ADMIN-03/04/05/06/07 at 390 / 768 / 1024 / 1440, in Light, Dark and System, with a real owner account; the invite → accept → roles/campuses journey (Mailpit); adding and renaming a campus against a running API. 02-C stays `IN_PROGRESS`.

---

# 12. PHASE 04 — ADMISSIONS

## Phase Status

```text
NOT_STARTED
```

## Phase Completion

```text
0 / 10 tasks
```

| Task | Description | Status |
|---|---|---|
| T04-01 | Lead Foundation | `NOT_STARTED` |
| T04-02 | Lead Pipeline | `NOT_STARTED` |
| T04-03 | Counselling | `NOT_STARTED` |
| T04-04 | Applications | `NOT_STARTED` |
| T04-05 | Application Review | `NOT_STARTED` |
| T04-06 | Document Verification | `NOT_STARTED` |
| T04-07 | Admission Approval | `NOT_STARTED` |
| T04-08 | Student Creation | `NOT_STARTED` |
| T04-09 | Admissions Communication | `NOT_STARTED` |
| T04-10 | Admissions Tests | `NOT_STARTED` |

---

# 13. PHASE 05 — ACADEMICS

## Phase Status

```text
NOT_STARTED
```

## Phase Completion

```text
0 / 12 tasks
```

| Task | Description | Status |
|---|---|---|
| T05-01 | Courses | `NOT_STARTED` |
| T05-02 | Curriculum | `NOT_STARTED` |
| T05-03 | Batches | `IN_PROGRESS` (slice 02-6: ACA-05/06/07 implemented, tested and browser-verified on the disposable database; not committed) |
| T05-04 | Timetable | `NOT_STARTED` |
| T05-05 | Attendance | `NOT_STARTED` |
| T05-06 | Faculty | `NOT_STARTED` |
| T05-07 | Training | `NOT_STARTED` |
| T05-08 | Examinations | `NOT_STARTED` |
| T05-09 | Results | `NOT_STARTED` |
| T05-10 | Certificates | `NOT_STARTED` |
| T05-11 | Academic Reports | `NOT_STARTED` |
| T05-12 | Academic Tests | `NOT_STARTED` |

---

# 14. PHASE 06 — FINANCE

## Phase Status

```text
NOT_STARTED
```

## Phase Completion

```text
0 / 10 tasks
```

| Task | Description | Status |
|---|---|---|
| T06-01 | Finance Foundation | `NOT_STARTED` |
| T06-02 | Fee Structure | `NOT_STARTED` |
| T06-03 | Invoices | `NOT_STARTED` |
| T06-04 | Payments | `NOT_STARTED` |
| T06-05 | Outstanding | `NOT_STARTED` |
| T06-06 | Refunds | `NOT_STARTED` |
| T06-07 | Finance Reports | `NOT_STARTED` |
| T06-08 | Payment Integration | `NOT_STARTED` |
| T06-09 | Financial Security | `NOT_STARTED` |
| T06-10 | Finance Tests | `NOT_STARTED` |

---

# 15. PHASE 07 — COMPLIANCE

## Phase Status

```text
NOT_STARTED
```

## Phase Completion

```text
0 / 7 tasks
```

| Task | Description | Status |
|---|---|---|
| T07-01 | Compliance Dashboard | `NOT_STARTED` |
| T07-02 | Requirements | `NOT_STARTED` |
| T07-03 | Compliance Documents | `NOT_STARTED` |
| T07-04 | Inspections | `NOT_STARTED` |
| T07-05 | Corrective Actions | `NOT_STARTED` |
| T07-06 | Compliance Audit | `NOT_STARTED` |
| T07-07 | Compliance Notifications | `NOT_STARTED` |

---

# 16. PHASE 08 — PLACEMENT

## Phase Status

```text
NOT_STARTED
```

## Phase Completion

```text
0 / 6 tasks
```

| Task | Description | Status |
|---|---|---|
| T08-01 | Placement Dashboard | `NOT_STARTED` |
| T08-02 | Eligible Students | `NOT_STARTED` |
| T08-03 | Companies | `NOT_STARTED` |
| T08-04 | Opportunities | `NOT_STARTED` |
| T08-05 | Placement Tracking | `NOT_STARTED` |
| T08-06 | Alumni | `NOT_STARTED` |

---

# 17. PHASE 09 — COMMUNICATION

## Phase Status

```text
NOT_STARTED
```

## Phase Completion

```text
0 / 11 tasks
```

| Task | Description | Status |
|---|---|---|
| T09-01 | Communication Foundation | `NOT_STARTED` |
| T09-02 | WhatsApp | `NOT_STARTED` |
| T09-03 | Email | `NOT_STARTED` |
| T09-04 | SMS | `NOT_STARTED` |
| T09-05 | Voice | `NOT_STARTED` |
| T09-06 | Conversation Workspace | `NOT_STARTED` |
| T09-07 | Contacts | `NOT_STARTED` |
| T09-08 | Templates | `NOT_STARTED` |
| T09-09 | Broadcasts | `NOT_STARTED` |
| T09-10 | Communication Analytics | `NOT_STARTED` |
| T09-11 | Provider Abstraction | `NOT_STARTED` |

---

# 18. PHASE 10 — AUTOMATION

## Phase Status

```text
NOT_STARTED
```

## Phase Completion

```text
0 / 7 tasks
```

| Task | Description | Status |
|---|---|---|
| T10-01 | Workflow Model | `NOT_STARTED` |
| T10-02 | Workflow List | `NOT_STARTED` |
| T10-03 | Workflow Builder | `NOT_STARTED` |
| T10-04 | AI Agents | `NOT_STARTED` |
| T10-05 | Executions | `NOT_STARTED` |
| T10-06 | Automation Security | `NOT_STARTED` |
| T10-07 | Automation Reliability | `NOT_STARTED` |

---

# 19. PHASE 11 — AI

## Phase Status

```text
NOT_STARTED
```

## Phase Completion

```text
0 / 12 tasks
```

| Task | Description | Status |
|---|---|---|
| T11-01 | AI Foundation | `NOT_STARTED` |
| T11-02 | AI Assistant | `NOT_STARTED` |
| T11-03 | AI Resolution | `NOT_STARTED` |
| T11-04 | Knowledge | `NOT_STARTED` |
| T11-05 | AI Analytics | `NOT_STARTED` |
| T11-06 | SQL/Data Agent | `NOT_STARTED` |
| T11-07 | AI Execution | `NOT_STARTED` |
| T11-08 | AI Configuration | `NOT_STARTED` |
| T11-09 | AI Guardrails | `NOT_STARTED` |
| T11-10 | AI Human Approval | `NOT_STARTED` |
| T11-11 | AI Failure Handling | `NOT_STARTED` |
| T11-12 | AI Security Tests | `NOT_STARTED` |

---

# 20. PHASE 12 — ANALYTICS

## Phase Status

```text
NOT_STARTED
```

## Phase Completion

```text
0 / 7 tasks
```

| Task | Description | Status |
|---|---|---|
| T12-01 | Executive Analytics | `NOT_STARTED` |
| T12-02 | Admissions Analytics | `NOT_STARTED` |
| T12-03 | Finance Analytics | `NOT_STARTED` |
| T12-04 | Academic Analytics | `NOT_STARTED` |
| T12-05 | Marketing Analytics | `NOT_STARTED` |
| T12-06 | AI Analytics | `NOT_STARTED` |
| T12-07 | Analytics Security | `NOT_STARTED` |

---

# 21. PHASE 13 — STUDENT PORTAL

## Phase Status

```text
NOT_STARTED
```

## Phase Completion

```text
0 / 11 tasks
```

| Task | Description | Status |
|---|---|---|
| T13-01 | Student Authentication | `NOT_STARTED` |
| T13-02 | Student Dashboard | `NOT_STARTED` |
| T13-03 | My Course | `NOT_STARTED` |
| T13-04 | Attendance | `NOT_STARTED` |
| T13-05 | Training | `NOT_STARTED` |
| T13-06 | Examinations | `NOT_STARTED` |
| T13-07 | Fees | `NOT_STARTED` |
| T13-08 | Certificates | `NOT_STARTED` |
| T13-09 | Placement | `NOT_STARTED` |
| T13-10 | Profile | `NOT_STARTED` |
| T13-11 | Student Security | `NOT_STARTED` |

---

# 22. PHASE 14 — PUBLIC WEBSITE

## Phase Status

```text
NOT_STARTED
```

## Phase Completion

```text
0 / 7 tasks
```

| Task | Description | Status |
|---|---|---|
| T14-01 | Public Website Foundation | `NOT_STARTED` |
| T14-02 | Home | `NOT_STARTED` |
| T14-03 | Features | `NOT_STARTED` |
| T14-04 | Solutions | `NOT_STARTED` |
| T14-05 | Pricing | `NOT_STARTED` |
| T14-06 | Request Demo | `NOT_STARTED` |
| T14-07 | Contact | `NOT_STARTED` |

---

# 23. PHASE 15 — SAAS BILLING & OPERATIONS

## Phase Status

```text
NOT_STARTED
```

## Phase Completion

```text
0 / 6 tasks
```

| Task | Description | Status |
|---|---|---|
| T15-01 | Subscription Enforcement | `NOT_STARTED` |
| T15-02 | Usage Limits | `NOT_STARTED` |
| T15-03 | Billing Reconciliation | `NOT_STARTED` |
| T15-04 | Failed Payment Handling | `NOT_STARTED` |
| T15-05 | Tenant Provisioning Reliability | `NOT_STARTED` |
| T15-06 | Platform Operational Monitoring | `NOT_STARTED` |

---

# 24. PHASE 16 — SECURITY & HARDENING

## Phase Status

```text
NOT_STARTED
```

## Phase Completion

```text
0 / 12 tasks
```

| Task | Description | Status |
|---|---|---|
| T16-01 | Authentication Security Review | `NOT_STARTED` |
| T16-02 | Authorization Review | `NOT_STARTED` |
| T16-03 | Tenant Isolation Review | `NOT_STARTED` |
| T16-04 | API Security Review | `NOT_STARTED` |
| T16-05 | Database Security Review | `NOT_STARTED` |
| T16-06 | File Security Review | `NOT_STARTED` |
| T16-07 | AI Security Review | `NOT_STARTED` |
| T16-08 | Communication Security | `NOT_STARTED` |
| T16-09 | Audit Review | `NOT_STARTED` |
| T16-10 | Dependency Security | `NOT_STARTED` |
| T16-11 | Performance Review | `NOT_STARTED` |
| T16-12 | Accessibility Review | `NOT_STARTED` |

---

# 25. PHASE 17 — PRODUCTION READINESS

## Phase Status

```text
NOT_STARTED
```

## Phase Completion

```text
0 / 13 tasks
```

| Task | Description | Status |
|---|---|---|
| T17-01 | Production Environment | `NOT_STARTED` |
| T17-02 | Database Migration Process | `NOT_STARTED` |
| T17-03 | Backup & Restore | `NOT_STARTED` |
| T17-04 | Monitoring | `NOT_STARTED` |
| T17-05 | Logging | `NOT_STARTED` |
| T17-06 | Alerting | `NOT_STARTED` |
| T17-07 | Disaster Recovery | `NOT_STARTED` |
| T17-08 | Production Smoke Tests | `NOT_STARTED` |
| T17-09 | Security Smoke Tests | `NOT_STARTED` |
| T17-10 | Production Performance Test | `NOT_STARTED` |
| T17-11 | Production UI Review | `NOT_STARTED` |
| T17-12 | Documentation Review | `NOT_STARTED` |
| T17-13 | Release Checklist | `NOT_STARTED` |

---

# 26. CROSS-CUTTING STATUS

| Area | Status | Notes |
|---|---|---|
| Design System | `NOT_STARTED` | Tokens/components pending implementation |
| Accessibility | `NOT_STARTED` | Foundation pending |
| Authentication | `NOT_STARTED` | Phase 01 |
| Authorization | `NOT_STARTED` | Phase 01 |
| Multi-Tenancy | `NOT_STARTED` | Phase 01 |
| Tenant Isolation | `NOT_STARTED` | Phase 01 |
| Audit | `NOT_STARTED` | Foundation pending |
| Observability | `NOT_STARTED` | Production phase |
| AI Guardrails | `NOT_STARTED` | Phase 11 |
| SQL Agent Security | `NOT_STARTED` | Phase 11 |
| Communication Security | `NOT_STARTED` | Phase 09 |
| Billing Security | `NOT_STARTED` | Phase 15 |
| Backup / Restore | `NOT_STARTED` | Phase 17 |

---

# 27. UI IMPLEMENTATION STATUS

Counts of the screen entries in UI-SCREENS.md (corrected 2026-10-28, R0). The per-screen inventory, with the evidence for each status, is in [docs/architecture/requirements-traceability.md](docs/architecture/requirements-traceability.md) §5.

- **Defined:** a headed screen entry in UI-SCREENS.md. There are 217, not the ~222 stated elsewhere (INC-01).
- **Built and merged:** the screen exists on `main` with automated tests, recorded in this file.
- **In progress:** built in the working tree, not yet committed.
- **Browser-verified:** the §57 gate (CLAUDE.md) checked in a real browser at the four widths and in the three themes. §48 requires responsive behaviour before a screen counts as implemented, so no screen meets §48 yet.

| Experience | Defined | Built and merged | In progress | Deferred by approval | Browser-verified (§57) |
|---|---|---|---|---|---|
| Platform Control Plane (PLAT 53, PAUTH 7) | 60 | 9, plus PLAT-52 partial (D9B-8) | 3 (PLAT-04/05/06 minimal, 02-C) | 0 | 0 (PLAT-04/05/06 core journey only, 2026-10-25) |
| Tenant Application (AUTH, AUTHZ, RESOURCE, DASH, GROW, ADM, ACA, FIN, COM, PLC, COMMS, AUTO, AI, ANA, ADMIN) | 141 | 33 | 5 (ADMIN-03 … ADMIN-07, 02-C) | 5 (GROW-07, GROW-10, FIN-01, FIN-09, FIN-10) | 0 (FIN-05 and FIN-07 print output only, V-02) |
| Student Portal (STU) | 10 | 0 | 0 | 0 | 0 |
| Public Website (PUB; INC-03) | 6 | 0 | 0 | 0 | 0 |
| **Total** | **217** | **42, plus 1 partial** | **8** | **5** | **0** |

### Important

Screen count is a planning metric only.

It must NOT be used as the sole measure of project completion.

A screen is only considered implemented when its required underlying behavior is also implemented.

---

# 28. PAGE TEMPLATE STATUS

| Template | Status |
|---|---|
| T01 Dashboard | `NOT_STARTED` |
| T02 Data List | `NOT_STARTED` |
| T03 Detail | `NOT_STARTED` |
| T04 Form | `NOT_STARTED` |
| T05 Wizard | `NOT_STARTED` |
| T06 Kanban | `NOT_STARTED` |
| T07 Calendar | `NOT_STARTED` |
| T08 Communication Workspace | `NOT_STARTED` |
| T09 AI Workspace | `NOT_STARTED` |
| T10 Analytics | `NOT_STARTED` |
| T11 Workflow Builder | `NOT_STARTED` |
| T12 Tenant 360 | `NOT_STARTED` |
| T13 Platform Operations | `NOT_STARTED` |
| T14 Support Workspace | `NOT_STARTED` |
| T15 Settings | `NOT_STARTED` |
| T16 Authentication | `NOT_STARTED` |
| T17 Student Portal | `NOT_STARTED` |
| T18 Public Website | `NOT_STARTED` |

---

# 29. COMPONENT LIBRARY STATUS

## Core Components

| Component | Status |
|---|---|
| AppShell | `COMPLETED` (T00-08, PR #10, `ApplicationShell`; INC-28) |
| Sidebar | `COMPLETED` (T00-08, PR #10, `AppSidebar` + `AppNavigation`) |
| TopBar | `COMPLETED` (T00-08, PR #10, `AppHeader`) |
| PageHeader | `COMPLETED` (T00-08, PR #10; responsive actions T00-09, PR #11) |
| Breadcrumb | `COMPLETED` (T00-08, PR #10, `Breadcrumbs`) |
| GlobalSearch | `COMPLETED` (T00-08, PR #10, `CommandSearch`; entry point only) |
| TenantContext | `NOT_STARTED` (needs authentication and tenancy) |
| CampusSwitcher | `NOT_STARTED` (needs authentication and tenancy) |
| NotificationCenter | `COMPLETED` (T00-08, PR #10; static data) |
| UserMenu | `COMPLETED` (T00-08, PR #10; no authentication) |
| Button | `COMPLETED` (T00-07A, PR #7) |
| IconButton | `COMPLETED` (T00-07A, PR #7) |
| Input | `COMPLETED` (T00-07B, PR #8) |
| Select | `COMPLETED` (T00-07B, PR #8) |
| Combobox | `COMPLETED` (T00-07B, PR #8) |
| DatePicker | `COMPLETED` (T00-07B, PR #8) |
| FileUpload | `COMPLETED` (T00-07B, PR #8) |
| Tabs | `COMPLETED` (T00-07A, PR #7) |
| Card | `COMPLETED` (T00-07A, PR #7) |
| Badge | `COMPLETED` (T00-07A, PR #7) |
| DataTable | `COMPLETED` (T00-07C, PR #9) |
| FilterBar | `COMPLETED` (T00-07C, PR #9) |
| Pagination | `COMPLETED` (T00-07C, PR #9) |
| Drawer | `COMPLETED` (T00-07C, PR #9) |
| Modal | `COMPLETED` (T00-07C, PR #9, `Dialog`) |
| Dialog | `COMPLETED` (T00-07C, PR #9, `AlertDialog`; INC-18) |
| Toast | `COMPLETED` (T00-07C, PR #9) |
| Alert | `COMPLETED` (T00-07A, PR #7) |
| Timeline | `COMPLETED` (T00-07A, PR #7) |
| KPI | `COMPLETED` (T00-07A, PR #7) |
| ChartCard | `NOT_STARTED` (deferred from 07C, INC-19) |
| EmptyState | `COMPLETED` (T00-07A, PR #7) |
| ErrorState | `COMPLETED` (T00-07A, PR #7) |
| Skeleton | `COMPLETED` (T00-07A, PR #7) |
| PermissionGate | `NOT_STARTED` |

Also implemented outside this list: Textarea and Checkbox (T00-07B, PR #8); Popover, Tooltip, DropdownMenu, ContextMenu, Search, RadioGroup, Switch and TimePicker (T00-07C, PR #9). T00-08 also adds PageContainer/PageContent, SkipNavigation, MobileNavigation, ShellLoading/ShellError and PublicSiteShell (`COMPLETED`, PR #10). T00-09 adds the layout primitives Container, Stack, Inline, Grid/GridItem, Section, SplitLayout, ActionBar and Show (`COMPLETED`, PR #11; docs/architecture/layout.md). T00-10 hardens the library for WCAG 2.2 AA without API changes; the accessibility contract, test helpers and guards are `READY_FOR_REVIEW` (docs/architecture/accessibility.md).

---

# 30. ENTERPRISE COMPONENT STATUS

| Component | Status |
|---|---|
| TenantHealthCard | `NOT_STARTED` |
| SubscriptionCard | `NOT_STARTED` |
| UsageMeter | `NOT_STARTED` |
| RevenueCard | `NOT_STARTED` |
| PlatformHealthCard | `NOT_STARTED` |
| IncidentCard | `NOT_STARTED` |
| SupportSessionBanner | `NOT_STARTED` |
| AuditTimeline | `NOT_STARTED` |
| ProvisioningProgress | `NOT_STARTED` |
| SystemStatus | `NOT_STARTED` |

---

# 31. TENANT COMPONENT STATUS

| Component | Status |
|---|---|
| AdmissionFunnel | `NOT_STARTED` |
| StudentCard | `NOT_STARTED` |
| CourseCard | `NOT_STARTED` |
| BatchCard | `NOT_STARTED` |
| TrainingProgress | `NOT_STARTED` |
| AttendanceSummary | `NOT_STARTED` |
| FeeSummary | `NOT_STARTED` |
| ComplianceSummary | `NOT_STARTED` |
| PlacementPipeline | `NOT_STARTED` |

---

# 32. AI COMPONENT STATUS

| Component | Status |
|---|---|
| AIAssistant | `NOT_STARTED` |
| AISuggestion | `NOT_STARTED` |
| AIAction | `NOT_STARTED` |
| AIExecution | `NOT_STARTED` |
| AISource | `NOT_STARTED` |
| AIConfidence | `NOT_STARTED` |
| AIApproval | `NOT_STARTED` |

---

# 33. ARCHITECTURE READINESS

| Area | Status |
|---|---|
| Product Definition | `READY` |
| Application Flow | `READY` |
| Architecture Specification | `READY` |
| Platform Control Plane Specification | `READY` |
| Design System | `READY` |
| Screen Inventory | `READY` |
| Claude Development Rules | `READY` |
| Task Roadmap | `READY` |
| Development Tracking | `READY` |
| Repository Structure (T00-01) | `COMPLETED` |
| Development Toolchain (T00-02) | `COMPLETED` |
| Local Docker Infrastructure (T00-03) | `COMPLETED` |
| Environment Configuration (T00-04) | `COMPLETED` |
| CI Foundation (T00-05) | `COMPLETED` |
| Design Token Foundation (T00-06) | `COMPLETED` |
| Core Component Library (T00-07) | `COMPLETED` (PR #7, PR #8, PR #9) |
| Application Shell (T00-08) | `COMPLETED` (PR #10) |
| Responsive Layout Foundation (T00-09) | `COMPLETED` (PR #11) |
| Accessibility Foundation (T00-10) | `COMPLETED` (PR #12) |
| Accessibility Token Correction (T00-10A) | `COMPLETED` (PR #13) |
| Architecture Review (T01-00) | `COMPLETED` (approved; D1–D22) |
| Backend, Database & API Foundation (T01-01) | `READY_FOR_REVIEW` |
| Architecture Decision Records | `READY_FOR_REVIEW` (ADR-0001 … ADR-0006) |
| Production Implementation | `NOT_STARTED` |

---

# 34. CURRENT BLOCKERS

## Blocker 1

```text
None
```

---

# 35. CURRENT RISKS

The following should be monitored during implementation.

### RISK-01 — Scope Size

MTI 360 contains a large number of functional areas and screens.

**Mitigation:**

Use vertical slices and reusable components.

---

### RISK-02 — Multi-Tenant Security

Cross-tenant leakage would be a critical platform failure.

**Mitigation:**

Treat tenant isolation as a foundational architecture and continuously test it.

---

### RISK-03 — UI Duplication

Large screen count may lead to duplicated components.

**Mitigation:**

Use page templates and shared component library.

---

### RISK-04 — AI Overreach

AI functionality can introduce security and data-boundary risks.

**Mitigation:**

Use explicit tools, permissions, tenant context, approvals and execution auditing.

---

### RISK-05 — Architecture Drift

Implementation may diverge from specification as development progresses.

**Mitigation:**

Keep specification documents version controlled and update them when architectural decisions change.

---

### RISK-06 — Premature Feature Development

Building advanced AI/analytics before core workflows are stable can increase complexity.

**Mitigation:**

Follow the phase dependencies.

---

### RISK-07 — Production Readiness Gap

A working development environment does not automatically mean production readiness.

**Mitigation:**

Maintain a dedicated Phase 16 and Phase 17 hardening/release cycle.

---

# 36. CURRENT DECISIONS

The following decisions are currently established.

### DEC-001 — True Multi-Tenant SaaS

MTI 360 is a multi-tenant SaaS platform.

---

### DEC-002 — Separate Platform Control Plane

Platform administration is separate from tenant administration.

---

### DEC-003 — Four Experiences

```text
Platform
Tenant
Student
Public
```

---

### DEC-004 — Tenant Isolation

Tenant isolation is enforced server-side and is not a frontend-only feature.

---

### DEC-005 — Premium Maritime Design

MTI 360 uses a distinct premium maritime visual identity defined in `DESIGN-SYSTEM.md`.

---

### DEC-006 — Reusable UI Architecture

The product uses page templates and reusable components instead of implementing every screen independently.

---

### DEC-007 — Controlled AI

AI actions are permission-aware, tenant-scoped and auditable.

---

### DEC-008 — SQL/Data Agent

The SQL/Data Agent is read-only by default.

---

### DEC-009 — Vertical Slice Development

Major features should be implemented end-to-end rather than as disconnected UI-only modules.

---

### DEC-010 — Technology Stack Confirmed

Next.js + React + TypeScript; Python + FastAPI; PostgreSQL + SQLAlchemy + Alembic; Redis; S3-compatible storage; Docker Compose (T00-03); modular monolith. See `docs/adr/0001-stack.md`.

---

### DEC-011 — Monorepo Layout

Single monorepo; specifications stay at the root; migrations in `backend/migrations/`; one Next.js app for four experiences. See `docs/adr/0002-monorepo-layout.md`.

---

### DEC-012 — Marketing Website ≠ Tenant Public Website

The root landing page is the MTI 360 marketing website, not the Tenant Public Website and not part of the application. See `docs/adr/0003-marketing-vs-tenant-public-website.md`.

---

### DEC-013 — Tenant Isolation Layers

Server-side context, tenant-scoped repositories, automatic ORM filter, PostgreSQL RLS and composite foreign keys, with a mandatory cross-tenant test gate. See `docs/adr/0004-tenant-isolation.md`.

---

### DEC-014 — Identity and Session Realms

Separate platform identity; opaque server-side sessions; realm-specific cookies; explicit, audited support sessions. See `docs/adr/0005-identity-and-session-realms.md`.

---

### DEC-015 — API Prefixes

`/api/v1/platform/*`, `/api/v1/*` (tenant), `/api/v1/student/*`, `/api/v1/public/*`, `/api/v1/webhooks/*`. See `docs/adr/0006-api-prefixes.md`.

---

### DEC-016 — Local Infrastructure (T00-03)

Hybrid development (infrastructure in Docker, apps native). PostgreSQL 18 via `pgvector/pgvector:0.8.6-pg18-trixie` (pgvector not enabled), Redis 8.8, SeaweedFS 4.47 as the S3-compatible emulator (MinIO community edition archived), Mailpit 1.31. Compose project `mti360`, volumes `mti360_*`, ports on `127.0.0.1`. See `docs/runbooks/local-development.md`.

---

### DEC-017 — Migrate and Worker Deferred (T00-03 D4)

The Alembic `migrate` service and the background `worker` (with the queue-library choice ADR-0001 placed in T00-03) are added by the first tasks that need them.

---

### DEC-018 — Environment Configuration (T00-04 D1–D5)

Four environments validated at startup. D1: database TLS (`ssl=require` or stricter) in staging/production. D2: frontend `server-only` marker package. D3: staging as strict as production except `LOG_LEVEL=DEBUG`. D4: staging/production never read `.env` files (process environment / secret manager only). D5: dependency-free `pnpm check:env` in `pnpm check`; gitleaks in T00-05. See `docs/architecture/environments.md`.

---

### DEC-021 — Core Component Library (T00-07 D1–D14, ADR-0008)

Delivered in three slices (07A infrastructure/display/states, 07B forms, 07C overlays/data), each with its own PR and merge commit. React Aria Components as the headless primitive layer and Lucide as the single icon family, both behind design-system boundaries enforced by tests. Component-token layer and new interaction tokens; no arbitrary Tailwind values. `/design-system` showcase only in development/test. Spec inconsistencies INC-18 … INC-21 recorded. See `docs/architecture/components.md`.

---

### DEC-020 — Design Token Foundation (T00-06 D1–D10, ADR-0007)

Tailwind CSS 4.3 (CSS-first `@theme`) over three token layers: primitives (DESIGN-SYSTEM.md palette verbatim + documented derived mixes; the only raw colours) → semantic tokens with separate Light and Dark mappings switched by `data-theme` → Tailwind utilities; Tailwind defaults removed; no `dark:` in components. Self-hosted Inter; system monospace. Theme preference `light | dark | system` in `localStorage` (`mti360.theme`, default `system`) applied by a pre-paint script; per-user persistence in Phase 01. Contrast conflicts of specification colours recorded as INC-17 (DESIGN-SYSTEM.md unchanged). See `docs/architecture/design-tokens.md`.

---

### DEC-019 — CI Foundation (T00-05 D1–D10)

Single required status `ci-ok` over parallel jobs repo, frontend, backend, secrets, docker; CodeQL and audits reporting only. Actions pinned by commit SHA (release >= 7 days old); gitleaks/actionlint checksum-verified; no secrets in CI. Dependabot only for github-actions, docker and docker-compose (pnpm 11 and uv compatibility not established). Git workflow: feature branch → PR → Create a merge commit → `main`; the future `main` ruleset (PR, 0 approvals, conversations resolved, merge commit only, `ci-ok` up to date, no force push, no deletion) is documented in `docs/architecture/ci.md` and not yet applied.

---

# 37. RECENT CHANGES

| Date | Change | Impact |
|---|---|---|
| 2026-09-25 | `CLAUDE.md` created | Development rules established |
| 2026-09-25 | `TASKS.md` created | Implementation roadmap established |
| 2026-09-25 | `DEVELOPMENT-STATUS.md` created | Live tracking established |
| 2026-09-26 | Repository audit completed | Actual repository state established (specs + static marketing website only) |
| 2026-09-26 | T00-01 Repository Structure implemented | `READY_FOR_REVIEW`; ADRs 0001–0006 recorded |
| 2026-09-26 | T00-01 reviewed and merged to `main` | `COMPLETED` |
| 2026-09-26 | T00-02 Development Environment implemented | `READY_FOR_REVIEW` on `feat/T00-02-development-environment`; toolchain pinned |
| 2026-09-26 | T00-02 merged to `main` (PR #1, `03b3bec`) | `COMPLETED` |
| 2026-09-26 | T00-03 Docker Development Environment implemented | `READY_FOR_REVIEW` on `feat/T00-03-docker`; local infrastructure + app images |
| 2026-09-26 | T00-03 merged to `main` (PR #3, `c7b769b`) | `COMPLETED` |
| 2026-09-26 | T00-04 Environment Configuration implemented | `READY_FOR_REVIEW` on `feat/T00-04-environment-configuration`; validated per-environment settings |
| 2026-09-27 | T00-04 merged to `main` (PR #4, `09a7413`) | `COMPLETED` |
| 2026-09-27 | T00-05 CI Foundation implemented | `READY_FOR_REVIEW` on `feat/T00-05-ci-foundation`; CI with required `ci-ok`, secret scanning, Docker smoke test |
| 2026-09-27 | T00-05 merged to `main` (PR #5, `e335502`) | `COMPLETED` |
| 2026-09-27 | T00-06 Design Token Foundation implemented | `READY_FOR_REVIEW` on `feat/T00-06-design-tokens`; tokens, Tailwind v4, Light/Dark/System theme |
| 2026-09-27 | T00-06 merged to `main` (PR #6, `0f4346b`) | `COMPLETED` |
| 2026-09-27 | T00-07A components foundation implemented | `READY_FOR_REVIEW` on `feat/T00-07a-components-foundation`; 11 components, React Aria, Lucide, showcase |
| 2026-09-27 | T00-07A merged to `main` (PR #7, `8a370a4`) | `COMPLETED` |
| 2026-09-27 | T00-07B form components implemented | `READY_FOR_REVIEW` on `feat/T00-07b-form-components`; Field/Form + 7 form components |
| 2026-09-27 | T00-07B merged to `main` (PR #8, `1b8740c`) | `COMPLETED` |
| 2026-09-27 | T00-07C overlays, data and interaction controls implemented | `READY_FOR_REVIEW` on `feat/T00-07c-overlays-data`; 15 components + overlay infrastructure |
| 2026-09-28 | T00-07C merged to `main` (PR #9, `e69603e`) | T00-07 `COMPLETED` |
| 2026-09-28 | T00-08 Application Shell implemented | `READY_FOR_REVIEW` on `feat/T00-08-application-shell`; shell + four experience route boundaries |
| 2026-09-28 | T00-08 merged to `main` (PR #10, `4a47f98`) | `COMPLETED` |
| 2026-09-29 | T00-09 Responsive Layout Foundation implemented | `READY_FOR_REVIEW` on `feat/T00-09-responsive-layout`; layout primitives, shell integration, layout showcase |
| 2026-09-29 | T00-09 merged to `main` (PR #11, `265a06d`) | `COMPLETED` |
| 2026-09-29 | T00-10 Accessibility Foundation implemented | `READY_FOR_REVIEW` on `feat/T00-10-accessibility-foundation`; WCAG 2.2 AA contract, guards, helpers, 8 verified fixes, contract tests |
| 2026-09-30 | T00-10 merged to `main` (PR #12, `94cb752`) | `COMPLETED` |
| 2026-09-30 | T00-10A Accessibility Token Correction implemented | `READY_FOR_REVIEW` on `feat/T00-10a-accessibility-token-correction`; INC-24 resolved (Dark `*-text` → derived `*-300`), contrast helper, component regression |
| 2026-09-30 | T00-10A merged to `main` (PR #13, `9f00b2e`) | `COMPLETED`; Phase 00 complete |
| 2026-09-30 | T01-00 Architecture Review approved | `COMPLETED`; D1–D22 with the D10 and D14 amendments; Phase 01 re-sequenced |
| 2026-09-30 | T01-01 Backend, Database & API Foundation implemented | `READY_FOR_REVIEW` on `feat/T01-01-backend-foundation`; database/migrations, context, errors, logging, realm routers, CI PostgreSQL |
| 2026-10-01 | T01-01 merged to `main` (PR #14, `42bc8b1`) | `COMPLETED` |
| 2026-10-01 | T01-02 Audit Foundation implemented | `READY_FOR_REVIEW` on `feat/T01-02-audit-foundation`; audit_events, append-only, first RLS policies, audit and security-event writers |
| 2026-10-02 | T01-02 merged to `main` (PR #16, `91d0180`) | `COMPLETED` |
| 2026-10-02 | T01-03 Tenancy Core implemented | `READY_FOR_REVIEW` on `feat/T01-03-tenancy-core`; tenants, campuses, RLS, ORM filter, tenant-scoped repository, system_context, ADR-0014 |
| 2026-10-02 | T01-03 merged to `main` (PR #19, `f602631`) | `COMPLETED` |
| 2026-10-02 | T01-04 UI contract frozen (`30511bc`) | AUTH-01 … AUTH-08 specification; decisions D04, D19 |
| 2026-10-02 | T01-04 Tenant Identity & Authentication implemented | `READY_FOR_REVIEW` on `feat/T01-04-identity-authentication`; identity tables, RLS with pre-authentication lookup keys, sessions, CSRF, rate limits, lockout, reset, invitations, email, ADR-0015 |
| 2026-10-02 | T01-04 merged to `main` (PR #20, `daa6526`) | `COMPLETED` |
| 2026-10-02 | T01-05 architecture review; decisions D-B1 … D-B4 locked | Campus authorization, system-role mutability, permission identity and baseline, permission sync |
| 2026-10-02 | T01-05 UI contract frozen | AUTHZ-01, RESOURCE-01/02, NAV-01/02, SESSION-01, CAMPUS-01, DASH-01 (`docs/ui/T01-05-AUTHORIZATION-RBAC-UI.md`) |
| 2026-10-02 | T01-05 Authorization & RBAC implemented | `READY_FOR_REVIEW` on `feat/T01-05-authorization-rbac`; permission catalogue, tenant roles with database-enforced system-role immutability, effective permissions in the session and context, `authorize`/`require_permission`, route coverage, ADR-0016 |
| 2026-10-02 | T01-06 architecture review; decisions D6-1 … D6-5 locked | First platform administrator CLI, platform password recovery, lost-MFA reset, TOTP + recovery codes only, step-up permissions and 10-minute window (`docs/architecture/platform-identity.md`) |
| 2026-10-03 | T01-06 Platform Identity & MFA implemented | `READY_FOR_REVIEW` on `feat/T01-06-platform-identity-mfa`; platform identity and sessions, TOTP + recovery codes, step-up, password and MFA reset, optional tenant MFA, bootstrap CLI, ADR-0017 |
| 2026-10-03 | T01-07 architecture review; decisions D7-1 … D7-10 locked | Provisioning write path, platform user administration RLS, platform user invitations, suspend/reactivate step-up, self-protection, tenant suspension revokes sessions, recorded defaults (`docs/architecture/platform-administration.md`) |
| 2026-10-03 | T01-07 Platform Administration Foundation implemented | `READY_FOR_REVIEW` on `feat/T01-07-platform-administration`; provisioning, tenant suspension with session revocation, platform user administration and invitations, audit read, migration 0007, ADR-0018 |
| 2026-10-03 | T01-08 architecture review; decisions D8-1 … D8-4 locked | New invitee identity (narrow key), tenant audit visibility (tenant-realm events only), member lifecycle without global session revocation, self-protection and last owner (`docs/architecture/tenant-administration.md`) |
| 2026-10-03 | T01-08 Tenant Administration Foundation implemented | `READY_FOR_REVIEW` on `feat/T01-08-tenant-administration`; members, roles, campuses, tenant audit read, owner protection, development seed, migration 0008, ADR-0019 |
| 2026-10-03 | T01-06 merged to `main` (PR #25, `9fdb40a`) | `COMPLETED` |
| 2026-10-03 | T01-07 merged to `main` (PR #27, `fe0b019`) | `COMPLETED` |
| 2026-10-03 | T01-08 merged to `main` (PR #29, `fd70d7d`) | `COMPLETED` |
| 2026-10-04 | T01-09A Frontend Tenant Authentication & Session merged to `main` (PR #30, implementation `a4a3cfe`, merge `2af531b`) | `COMPLETED` |
| 2026-10-07 | T01-09B readiness review; UX contract frozen | `READY_FOR_IMPLEMENTATION`; B1 resolved; D9B-1 … D9B-12; D9B-8 (partial PLAT-52) and D9B-9 (tenant MFA → T01-09C) accepted (`docs/ui/T01-09B-PLATFORM-IDENTITY-MFA-UI.md`) |
| 2026-10-07 | T01-10 Security Verification Gate | `READY_WITH_D18_DEFERRED`; one defect fixed (gitleaks fixtures, `f55ff50`, `71f3d87`); stale T01-06/07/08 statuses corrected; D18 not run |
| 2026-10-07 | T01-09C Tenant MFA UX implemented | `READY_FOR_REVIEW` (second local commit on `feat/T01-09B-platform-identity-mfa-ux`); Sign-in security `/app/account/security`, tenant MFA set-up, recovery codes, turning off; completes D9B-9 |
| 2026-10-07 | T01-09B Platform Identity & MFA UX implemented | `READY_FOR_REVIEW` on `feat/T01-09B-platform-identity-mfa-ux`; platform sign-in, MFA verify and set-up, recovery codes, reset and invitation, platform console, step-up, partial PLAT-52, realm-scoped cookie forwarding |
| 2026-10-28 | R0 tracker correction; requirements traceability created | Phase 01 `COMPLETED` (per L1) with D18 deferred; T01-09 `COMPLETED` (PR #31); 02-5 merged (PR #34), still `IN_PROGRESS` (CI and D18 not recorded); Phase 03 `IN_PROGRESS`; screen counts corrected (§27); [requirements-traceability.md](docs/architecture/requirements-traceability.md) |

---

# 38. DEVELOPMENT LOG

Use this section as a chronological implementation record.

## Entry Template

```text
### YYYY-MM-DD — TASK-ID

Status:
COMPLETED

Summary:
...

Files:
...

Database:
...

API:
...

UI:
...

Tests:
...

Verification:
...

Known Issues:
...

Next:
...
```

---

# 39. FIRST DEVELOPMENT ENTRY

## 2026-09-25 — Specification Baseline

**Status:**

```text
COMPLETED
```

### Completed

The following product specification documents have been established:

```text
PRD.md
APP-FLOW.md
ARCHITECTURE.md
PLATFORM-ADMIN.md
DESIGN-SYSTEM.md
UI-SCREENS.md
CLAUDE.md
TASKS.md
DEVELOPMENT-STATUS.md
```

### Product Architecture

Four product experiences are defined:

```text
Platform Control Plane
Tenant Application
Student Portal
Public Website
```

### UI Architecture

Approximately 222 screens are defined across the four experiences.

Reusable page templates and component architecture are defined.

### Security Architecture

Core principles are defined for:

- authentication
- authorization
- tenant isolation
- audit
- controlled support access
- AI security

### Implementation

No production application code has been implemented yet.

---

## 2026-09-26 — T00-01 Repository Structure

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

Established the approved repository foundation without scaffolding any application code. Recorded the approved architecture decisions as ADRs and documented known specification inconsistencies without resolving them.

**Files:**

```text
Created:
  .gitignore  .gitattributes  .editorconfig
  .env.example  backend/.env.example  frontend/.env.example
  frontend/README.md  backend/README.md  database/README.md
  infrastructure/README.md  tests/README.md  scripts/README.md
  docs/README.md
  docs/adr/0001-stack.md … 0006-api-prefixes.md
  docs/architecture/repository-structure.md  tenancy.md  security.md
  docs/architecture/spec-inconsistencies.md
Changed:
  README.md (rewritten; previously empty)
  ARCHITECTURE.md, TASKS.md, CLAUDE.md, DEVELOPMENT-STATUS.md
  (targeted T00-01 notes only; no requirements removed)
Unchanged (verified by SHA-256):
  index.html  app.js  styles.css
```

**Database / API / UI:**

```text
None (out of scope for T00-01)
```

**Tests:**

```text
No automated tests existed yet at T00-01 (added from T00-02; CI from T00-05).
Checks performed: git renormalize dry run, git check-ignore for .env and
*.example, git diff --check, secret-pattern scan, SHA-256 comparison of
the marketing website files, scan for accidental scaffolding.
```

**Known Issues:**

```text
Specification inconsistencies recorded in
docs/architecture/spec-inconsistencies.md (open, not resolved).
Baseline tags are local only (not pushed).
```

**Next:**

```text
Review T00-01 -> main-branch step -> T00-02 Development Environment
```

---

## 2026-09-26 — T00-02 Development Environment

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

Established the development toolchain on `feat/T00-02-development-environment`: pinned runtimes and package managers, Next.js + TypeScript and FastAPI + uv foundations, lint/format/typecheck/test tooling, supply-chain controls and a root command matrix. Details: `docs/architecture/toolchain.md`.

**Files:**

```text
Created: .nvmrc, package.json, pnpm-workspace.yaml, pnpm-lock.yaml,
  .vscode/extensions.json, docs/architecture/toolchain.md,
  frontend/{package.json, tsconfig.json, next.config.ts, eslint.config.mjs,
  .prettierrc.json, .prettierignore, vitest.config.mts, vitest.setup.ts,
  src/app/layout.tsx, src/app/page.tsx, src/app/page.test.tsx},
  backend/{pyproject.toml, uv.lock, .python-version, app/__init__.py,
  app/main.py, app/core/__init__.py, app/core/config.py, tests/conftest.py,
  tests/unit/test_health.py, tests/unit/test_config.py}
Changed: README.md, frontend/README.md, backend/README.md,
  backend/.env.example (comments only), ARCHITECTURE.md (§5 note),
  TASKS.md, DEVELOPMENT-STATUS.md, docs/README.md,
  docs/architecture/repository-structure.md, docs/architecture/security.md
Unchanged (verified): index.html, app.js, styles.css
```

**Database / API / UI:**

```text
Database: none. API: GET /health (liveness only). UI: neutral root page only.
```

**Tests:**

```text
Frontend: 1 smoke test (Vitest). Backend: 7 smoke tests (pytest).
No business, tenancy, auth or database tests (later phases).
```

**Known Issues:**

```text
ESLint 9 is out of upstream support (ESLint 10 blocked by plugin peers).
GitHub default branch is still claude/compassionate-johnson-gxdgr9.
Agent-generated frontend/AGENTS.md + CLAUDE.md policy undecided.
```

**Next:**

```text
Review and merge T00-02 PR -> T00-03 Docker Development Environment
```

---

## 2026-09-26 — T00-03 Docker Development Environment

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

Local Docker infrastructure (PostgreSQL 18, Redis 8.8, SeaweedFS 4.47 S3, Mailpit 1.31) in Compose project `mti360`, PostgreSQL role bootstrap for future RLS, production-shaped non-root api and frontend images, and root `infra:*` / `stack:up` commands. Hybrid development: infrastructure in Docker, apps native. Coexists with the separately running ACRS project without affecting it.

**Files:**

```text
Created: compose.yaml, database/init/01-roles.sh,
  infrastructure/object-storage/create-bucket.sh, backend/Dockerfile,
  backend/.dockerignore, frontend/Dockerfile, frontend/Dockerfile.dockerignore,
  docs/runbooks/local-development.md
Changed: .env.example, backend/.env.example (S3 endpoint), frontend/next.config.ts,
  package.json, README.md, infrastructure/README.md, database/README.md,
  docs/architecture/toolchain.md, docs/architecture/repository-structure.md,
  ARCHITECTURE.md (§55 note), TASKS.md, DEVELOPMENT-STATUS.md
Unchanged (verified): index.html, app.js, styles.css; ACRS
```

**Database / API / UI:**

```text
Database: roles and privileges only — no tables, schemas, RLS policies,
extensions or migrations. API / UI: unchanged (GET /health, neutral page).
```

**Tests:**

```text
No new automated tests (infrastructure task). Verification recorded under
T00-03 above; pnpm check passes.
```

**Known Issues:**

```text
Upstream Postgres image trusts in-container loopback connections.
`compose up --wait` treats exited one-shot containers as failures (handled
by a separate `run --rm` init step).
Native `pnpm dev` reads ports from the shell, not from .env.
```

**Next:**

```text
Review and merge T00-03 PR -> T00-04 Environment Configuration
```

---

## 2026-09-26 — T00-04 Environment Configuration

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

Typed, validated configuration for development, test, staging and production. Backend `Settings` covers every template variable with per-environment rules and a value-free `ConfigurationError`; `backend/.env` is read only in development; staging/production use the process environment only. Frontend `env.ts` is server-only. `pnpm check:env` guards templates and tracked files. Development still needs zero configuration.

**Files:**

```text
Created: docs/architecture/environments.md, scripts/check-env.mjs,
  backend/tests/unit/test_settings_environments.py,
  backend/tests/unit/test_env_template.py, frontend/src/lib/env.ts,
  frontend/src/lib/env.test.ts
Changed: backend/app/core/config.py, backend/app/main.py (docstring),
  backend/tests/conftest.py, backend/tests/unit/test_config.py,
  backend/pyproject.toml (ruff S105-S107 ignored in tests only),
  .env.example, backend/.env.example, frontend/.env.example (comments only),
  package.json, frontend/package.json, pnpm-lock.yaml, scripts/README.md,
  README.md, backend/README.md, frontend/README.md, docs/README.md,
  docs/architecture/{security,toolchain,repository-structure}.md,
  ARCHITECTURE.md (§56 note), TASKS.md, DEVELOPMENT-STATUS.md
Unchanged (verified): compose.yaml, Dockerfiles, infrastructure and database
  scripts, ADRs, index.html, app.js, styles.css; ACRS
```

**Database / API / UI:**

```text
Database: none (connection settings validated only). API: unchanged
(GET /health; /docs only in development). UI: unchanged.
```

**Tests:**

```text
Backend 139 passed (was 7). Frontend 18 passed (was 1). pnpm check passes.
```

**Known Issues:**

```text
Staging/production require S3 access keys and SMTP credentials (strict D-matrix
reading); revisit if IAM roles or unauthenticated relays are chosen (Phase 17).
Bootstrap-superuser detection uses a fixed name list (postgres,
mti360_superuser). Unset deployed fields also report the rules their local
defaults would break (accurate, somewhat verbose). env.ts is not yet imported
by any page (first consumer: T00-08 shell / API proxy).
```

**Next:**

```text
Review and merge T00-04 PR -> T00-05 CI Foundation
```

---

## 2026-09-27 — T00-05 CI Foundation

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

GitHub Actions CI for every PR and push to `main`: parallel repo, frontend, backend, secrets and docker jobs that reuse the existing root scripts, aggregated into the single required status `ci-ok`. Least privilege, no secrets, SHA-pinned actions, checksum-verified tools, full-history gitleaks with a narrow allowlist and a detection self-test, Docker build and API smoke test. CodeQL and dependency audits report only. Dependabot for actions and images only. Future branch protection documented, not applied.

**Files:**

```text
Created: .github/workflows/{ci,codeql,audit}.yml, .github/dependabot.yml,
  .gitleaks.toml, scripts/ci/{install-tool,gitleaks-selftest,docker-smoke}.sh,
  docs/architecture/ci.md
Changed: package.json (scripts only), README.md, docs/README.md,
  docs/architecture/{toolchain,security,repository-structure}.md (§7: merge
  commit, not squash), scripts/README.md, TASKS.md, DEVELOPMENT-STATUS.md
Unchanged (verified): application code, Dockerfiles, compose.yaml,
  environment templates, lockfiles, ADRs, index.html, app.js, styles.css; ACRS
```

**Database / API / UI:**

```text
None.
```

**Tests:**

```text
No new application tests. pnpm check passes (18 frontend, 139 backend).
CI scripts verified locally, including negative cases (corrupted checksum,
self-test allowlist cases, compose without required variables).
```

**Known Issues:**

```text
GitHub-side behaviour (runner, CodeQL upload, Dependabot parsing of the
ARG-based Dockerfile FROM lines) is verified only after the first push.
uv 0.12.19 (T00-02 pin) is itself newer than 7 days; it is an explicit
toolchain pin, like pnpm, not a cooldown-governed dependency.
Dependabot for npm (pnpm 11) and uv is not enabled (compatibility).
```

**Next:**

```text
Review T00-05 -> push, PR, GitHub verification, merge commit -> apply the
documented branch protection -> T00-06 Design Token Foundation
```

---

## 2026-09-27 — T00-06 Design Token Foundation

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

Design-token foundation for all experiences: DESIGN-SYSTEM.md palette as primitives, semantic Light and Dark mappings, Tailwind CSS v4 theme with all defaults removed, self-hosted Inter, and the Light/Dark/System theme runtime (pre-paint, OS sync, cross-tab sync, local persistence) with an accessible theme selector on the neutral page. Contrast is tested in both themes.

**Files:**

```text
Created: frontend/postcss.config.mjs, frontend/src/app/globals.css,
  frontend/src/design-system/{README.md, tokens/*, theme/*, typography/fonts.ts},
  docs/architecture/design-tokens.md, docs/adr/0007-styling-tailwind-semantic-tokens.md
Changed: frontend/package.json, pnpm-lock.yaml (additions only),
  frontend/src/app/{layout.tsx, page.tsx, page.test.tsx}, frontend/README.md,
  README.md, ARCHITECTURE.md (§5 note), docs/README.md,
  docs/architecture/{repository-structure,toolchain,spec-inconsistencies}.md,
  TASKS.md, DEVELOPMENT-STATUS.md
Unchanged (verified): backend, database, Dockerfiles, compose.yaml,
  environment templates, CI workflows, ADR-0001..0006, DESIGN-SYSTEM.md,
  index.html, app.js, styles.css; ACRS
```

**Database / API / UI:**

```text
Database / API: none. UI: design tokens, theme runtime, ThemeSelector; the
neutral page is token-styled (still not a product screen).
```

**Tests:**

```text
Frontend 193 passed (was 18). Backend 139 passed. pnpm check passes.
Headless Chromium verification 68/68.
```

**Known Issues:**

```text
Several DESIGN-SYSTEM.md colours fail AA as text (INC-17): used for non-text
only; derived text tokens used instead. Tailwind still allows arbitrary
values and off-grid spacing (review rule; raw colours are test-blocked).
The pre-paint script needs the CSP nonce when CSP is introduced. Theme
preference is local only until Phase 01 identity. Responsive typography and
layout tokens are T00-09.
```

**Next:**

```text
Review T00-06 -> push, PR, CI, merge commit -> T00-07 Core Component Library
```

---

## 2026-09-27 — T00-07A Core Component Library: foundation slice

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

First of three T00-07 slices: React Aria Components and Lucide behind design-system boundaries, component infrastructure (cx/focusRing, icon set, axe helper, component tokens, interaction tokens, stronger guards) and eleven components — Button, IconButton, Card, Badge, Tabs, KPI, Timeline, Alert, Skeleton, EmptyState, ErrorState — with a development/test-only showcase.

**Files:**

```text
Created: frontend/src/design-system/{components/*, icons/, lib/, testing/,
  tokens/components.css}, frontend/src/app/design-system/{page,showcase,gate,
  showcase.test}, docs/architecture/components.md,
  docs/adr/0008-headless-primitives-and-icons.md
Changed: frontend/package.json, pnpm-lock.yaml (additions only),
  tokens/{primitives,semantic,tailwind}.css, tokens/{tokens,guard}.test.ts,
  app/globals.css, design-system/README.md, frontend/README.md, README.md,
  ARCHITECTURE.md (§5 note), docs/README.md,
  docs/architecture/{design-tokens,repository-structure,toolchain,
  spec-inconsistencies}.md, TASKS.md, DEVELOPMENT-STATUS.md
Unchanged (verified): backend, database, Docker/compose, CI workflows,
  environment templates, ADR-0001..0007, DESIGN-SYSTEM.md, theme runtime,
  root layout, neutral page, index.html, app.js, styles.css; ACRS
```

**Database / API / UI:**

```text
Database / API: none. UI: 11 library components and the /design-system
showcase (development/test only); no product screens.
```

**Tests:**

```text
Frontend 305 passed (was 193). Backend 139 passed. pnpm check passes.
Headless Chromium verification 70/70.
```

**Known Issues:**

```text
Specification gaps recorded, not resolved: INC-18 (component list, Modal vs
Dialog), INC-19 (chart palette), INC-20 (locale formats), INC-21 (tertiary
vs ghost). Filled destructive/success hover is an elevation change (no
dedicated hover colour token). React Aria Link navigates without client-side
routing until T00-08 adds a RouterProvider. The showcase is exposed if a
deployment omits APP_ENV (defaults to development, T00-04); deployments must
set APP_ENV.
```

**Next:**

```text
Review T00-07A -> push, PR, CI, merge commit -> T00-07B Form components
```

---

## 2026-09-27 — T00-07B Core Component Library: form components

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

Second T00-07 slice: a shared Field foundation and Form (native validation, server-error mapping), Input, Textarea, Checkbox, Select, Combobox, DatePicker (ISO API, en-IN, Monday-first product default with override) and FileUpload (client-side UX validation only), with showcase sections and a Student enquiry sample form.

**Files:**

```text
Created: frontend/src/design-system/components/{Field (Field.tsx, Listbox.tsx),
  Input, Textarea, Checkbox, Select, Combobox, DatePicker (+ date.ts),
  FileUpload (+ validate-files.ts)} with tests, frontend/src/app/design-system/
  showcase-forms.tsx
Changed: components/index.ts, icons/index.ts (form icons),
  app/design-system/showcase.tsx and showcase.test.tsx,
  docs/architecture/{components,spec-inconsistencies,repository-structure}.md,
  frontend and design-system READMEs, README.md, TASKS.md,
  DEVELOPMENT-STATUS.md
Unchanged (verified): package.json and lockfiles, tokens, vitest.setup.ts,
  07A components, theme runtime, root layout, neutral page, backend,
  database, Docker/compose, CI, environment templates, ADRs, DESIGN-SYSTEM.md,
  index.html, app.js, styles.css; ACRS
```

**Database / API / UI:**

```text
Database / API: none (FileUpload has no transport). UI: form components and
showcase sections; no product screens.
```

**Tests:**

```text
Frontend 396 passed (was 305). Backend 139 passed. pnpm check passes.
Headless Chromium verification 129/129.
```

**Known Issues:**

```text
While a Combobox popover is open, React Aria hides the rest of the page with
aria-hidden (not inert); axe reports aria-hidden-focus. Tab closes the popover
before focus moves (verified), so hidden content never receives focus.
React Aria clears server errors when the edit is committed (blur), not per
keystroke. Upload types/limits, required/success conventions and the first
day of the week are not specified (INC-22, INC-23, INC-20).
Full-screen mobile sheets for Select/DatePicker are deferred to 07C (Modal).
```

**Next:**

```text
Review T00-07B -> push, PR, CI, merge commit -> T00-07C Overlays and data components
```

---

## 2026-09-27 — T00-07C Core Component Library: overlays, data and interaction controls

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

Third T00-07 slice: shared overlay infrastructure, Dialog (Modal), AlertDialog, Popover, Tooltip, Drawer, DropdownMenu, ContextMenu and Toast; DataTable and Pagination; FilterBar, Search, RadioGroup, Switch and TimePicker — with showcase sections. ChartCard was not in the 07C scope and is deferred (INC-19).

**Files:**

```text
Created: frontend/src/design-system/components/{Overlay (overlay.ts,
  PanelDialog.tsx), Dialog (Dialog, AlertDialog), Popover, Tooltip, Drawer,
  Menu (MenuContent, DropdownMenu, ContextMenu), Toast, DataTable,
  Pagination, FilterBar, Search, Radio, Switch, TimePicker (+ time.ts)} with
  tests, frontend/src/app/design-system/showcase-overlays.tsx
Changed: components/index.ts, icons/index.ts (overlay, sort, paging, search
  and filter icons), Field/Listbox.tsx and DatePicker.tsx (shared popover
  surface only), Dialog/AlertDialog test hardening,
  app/design-system/showcase.tsx and showcase.test.tsx,
  docs/architecture/{components,spec-inconsistencies,repository-structure}.md,
  frontend and design-system READMEs, README.md, TASKS.md,
  DEVELOPMENT-STATUS.md
Unchanged (verified): package.json and lockfiles, tokens, theme runtime,
  07A/07B public APIs, root layout, neutral page, backend, database,
  Docker/compose, CI, environment templates, ADRs, DESIGN-SYSTEM.md,
  index.html, app.js, styles.css; ACRS
```

**Database / API / UI:**

```text
Database / API: none (DataTable and Search never fetch). UI: overlay, data and
interaction components and showcase sections; no product screens.
```

**Tests:**

```text
Frontend 482 passed (was 396). Backend 139 passed. pnpm check passes.
Headless Chromium verification 343/343.
```

**Known Issues:**

```text
Dark error-text on surface-elevated is 3.79:1 (INC-24): destructive menu items
keep a text-primary label at rest (error icon; error-text on error-surface
when focused); no token was changed. Toast uses React Aria UNSTABLE_Toast*
exports (pinned 1.21.1) behind the MTI 360 API (INC-25). After a pointer
press on an AlertDialog scrim, React Aria returns focus to the dialog within
a frame. TimePicker is keyboard-first (React Aria has no time list) and
normalises Unicode spaces in literal segments to keep server and client
text identical. ChartCard and PermissionGate/AccessDenied remain deferred.
```

**Next:**

```text
Review T00-07C -> push, PR, CI, merge commit -> T00-07 COMPLETED -> T00-08 Application Shell
```

---

## 2026-09-28 — T00-08 Application Shell & Experience Routing Foundation

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

Reusable application shell and the four experience route boundaries: `/platform` (Platform Administration), `/app` (Tenant Application), `/student` (Student Portal) and `/site` (Tenant Public Website preview), each with configuration-driven navigation placeholders, loading and error boundaries. Structural only — no authentication, authorization, tenant resolution or business modules. `/` stays the neutral root page: the marketing landing page is not integrated into Next.js (user decision, INC-26).

**Files:**

```text
Created: frontend/src/shells/ (ApplicationShell, AppHeader, AppSidebar,
  AppNavigation, navigation.ts, MobileNavigation, Breadcrumbs, PageHeader,
  PageContainer, SkipNavigation, UserMenu, NotificationCenter, CommandSearch,
  ShellBoundaries, PublicSiteShell, ExperienceFrame, ExperiencePlaceholder,
  ToastExample, experiences/{types,platform,tenant,student,public-site,index})
  with tests; frontend/src/app/{platform,app,student,site}/ (layout, loading,
  error, [[...slug]]/page); frontend/src/app/experience-routes.test.tsx;
  docs/architecture/application-shell.md
Created (design system): components/Router (NavigationProvider) with test
Changed: design-system/icons/index.ts (shell and navigation icons),
  design-system/components/index.ts (Router export),
  app/design-system/showcase.test.tsx (explicit 20 s budget for the
  whole-page axe test; no assertion changed),
  docs/architecture/{spec-inconsistencies,repository-structure}.md,
  docs/architecture/components.md, docs/README.md, frontend and
  design-system READMEs, README.md, TASKS.md, DEVELOPMENT-STATUS.md
Unchanged (verified): package.json and lockfiles, next.config.ts, tokens,
  theme runtime and storage key, 07A/07B/07C components and public APIs, root layout, neutral
  page, /design-system gate, backend, database, Dockerfiles and ignore files,
  compose, CI, environment templates, ADRs, DESIGN-SYSTEM.md, index.html,
  app.js, styles.css; ACRS
```

**Database / API / UI:**

```text
Database / API: none. UI: shell and placeholder pages that state the module is
not built; demo account/notification data is generic and static.
```

**Tests:**

```text
Frontend 555 passed (was 482). Backend 139 passed. pnpm check passes.
Headless Chromium verification 394/394.
```

**Known Issues:**

```text
Marketing site hosting is undecided (INC-26). /site/* differs from the
architecture's /sites/[site]/* rewrite target (INC-27). Shell names differ
between specifications (INC-28). TenantContext, CampusSwitcher and the
support-session banner slot need authentication/tenancy and are not built.
Collapsed rail items have no visible tooltip (names remain available to
assistive technology). Sidebar collapse state is not persisted.
```

**Next:**

```text
Review T00-08 -> push, PR, CI, merge commit -> T00-09 Responsive Foundation
```

---

## 2026-09-29 — T00-09 Responsive Layout Foundation

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

Reusable responsive layout primitives and conventions so future screens adapt consistently from 390px to 1440px+ without inventing layout rules. The T00-08 shell is integrated without API changes, and the layout is demonstrated with generic examples (development/test only). No business screens.

**Files:**

```text
Created: frontend/src/design-system/layout/ (responsive.ts, Container, Stack,
  Inline, Grid, Section, SplitLayout, ActionBar, Show, index.ts) with tests;
  frontend/src/app/design-system/showcase-layout.tsx;
  frontend/src/app/design-system/layout/ (page.tsx, layout-example.tsx, test);
  docs/architecture/layout.md
Changed: shells/PageContainer.tsx, shells/PageHeader.tsx (+ tests);
  design-system/components/Kpi, ErrorState, DataTable (+ tests; layout
  defects, no API change); design-system/lib/cx.ts (insetFocusRing);
  app/design-system/showcase.tsx (+ test); docs/architecture/{components,
  application-shell,spec-inconsistencies}.md, docs/README.md, README.md,
  frontend and design-system READMEs, TASKS.md, DEVELOPMENT-STATUS.md
Unchanged (verified): package.json and lockfiles, tokens and breakpoints,
  theme runtime, 07A/07B/07C and T00-08 public APIs, backend, database,
  Dockerfiles and ignore files, compose, CI, environment templates, ADRs,
  DESIGN-SYSTEM.md, index.html, app.js, styles.css; ACRS
```

**Database / API / UI:**

```text
Database / API: none. UI: layout primitives; generic layout examples with
sample maritime labels on development/test-only pages.
```

**Tests:**

```text
Frontend 609 passed (was 555). Backend 139 passed. pnpm check passes.
Headless Chromium verification 675/675 (includes the T00-08 regression).
```

**Known Issues:**

```text
Content-width caps (72/80rem) are below DESIGN-SYSTEM.md §82's typical
1200-1440px, and the layout primitive names are not in the specifications
(INC-29). Breakpoints are viewport-based: column counts must account for the
256px sidebar (documented). The KPI of a very large unabbreviated figure wraps
in narrow cells; compact formats are recommended. Full RTL is not implemented
(layout is direction-neutral).
```

**Next:**

```text
Review T00-09 -> push, PR, CI, merge commit -> T00-10 Accessibility Foundation
```

---

## 2026-09-29 — T00-10 Accessibility Foundation

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

Hardens the existing tokens, components, shell and layouts against WCAG 2.2 AA without redesign, new dependencies, token changes or public API changes. The work covers:

* a documented accessibility contract and screen checklist;
* a focus and reduced-motion base layer;
* shared test helpers and static guards;
* eight verified defects fixed;
* cross-component and shell regression suites.

No business screens.

**Files:**

```text
Created: docs/architecture/accessibility.md; frontend/src/design-system/
  testing/a11y.ts (+ test); frontend/src/app/globals.test.ts;
  design-system/components/accessibility.test.tsx;
  shells/ShellAccessibility.test.tsx
Changed: app/globals.css (focus fallback, reduced-motion net);
  tokens/guard.test.ts (3 guards), tokens/tokens.test.ts (non-text and
  INC-24 pairs); components Pagination, Tabs, Popover, FileUpload,
  DataTable, Search, Toast (+ tests), Combobox test; a11y-focus
  annotations in overlay.ts, PanelDialog, Listbox, MenuContent, DatePicker,
  Toast, ApplicationShell, PublicSiteShell; shells/Breadcrumbs.tsx;
  ShellUtilities/showcase/layout-example tests; docs/architecture/
  {components,application-shell,spec-inconsistencies}.md, docs/README.md,
  README.md, frontend and design-system READMEs, TASKS.md,
  DEVELOPMENT-STATUS.md
Unchanged (verified): package.json and lockfiles, tokens (primitive and
  semantic values), breakpoints, theme runtime, public component/shell/layout
  APIs, backend, database, Dockerfiles and ignore files, compose, CI,
  environment templates, ADRs, DESIGN-SYSTEM.md, index.html, app.js,
  styles.css; ACRS
```

**Database / API / UI:**

```text
Database / API: none. UI: no visual redesign; breadcrumb links are taller on
mobile (44px), tabs show an inset ring, focus fallback on native elements.
```

**Tests:**

```text
Frontend 684 passed (was 609). Backend 139 passed. pnpm check passes.
Headless Chromium verification 1386/1386 (includes the T00-08 and T00-09
suites).
```

**Known Issues:**

```text
Combobox: React Aria hides the page with aria-hidden while the list is open
(axe aria-hidden-focus, page-has-heading-one, region, scrollable-region-
focusable); documented, no repository exclusion, verified harmless. INC-24:
in Dark mode all four *-text state tokens on surface-elevated are below
4.5:1 (3.79-4.22) - field messages inside dialogs/drawers/popovers are
affected; needs a token decision. 32px sm and in-field controls meet 24px
(WCAG 2.5.8) but not the 44px convention. Collapsed rail has no visible
tooltip. Assistive-technology (NVDA/VoiceOver) spot checks remain for
Phase 16/17.
```

**Next:**

```text
Review T00-10 -> push, PR, CI, merge commit -> Phase 00 complete ->
PHASE 01 (T01-01 User Identity Model); decide INC-24 (token task)
```

---

## 2026-09-30 — T00-10A Accessibility Token Correction

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

Resolves INC-24. In Dark mode the four `*-text` state tokens failed WCAG 2.2 AA on elevated surfaces: 3.79–4.22:1 on `surface-elevated` / `surface-hover` and 4.00–4.45:1 on `surface-selected`. No existing primitive is a lighter step of these hues. So, as a user-approved narrow exception, four derived `*-300` steps were added using the documented formula, and only Dark `*-text` (plus its no-JavaScript fallback) was remapped to them. Contrast coverage now spans every surface, both at token level and as components render it. No business screens.

**Files:**

```text
Created: frontend/src/design-system/testing/contrast.ts;
  design-system/components/state-text.test.tsx
Changed: tokens/primitives.css (4 derived steps), tokens/semantic.css (Dark
  *-text, 8 lines), tokens/tokens.test.ts; app/design-system/
  showcase-overlays.tsx (+ showcase.test.tsx); Menu/MenuContent.tsx
  (comment only); docs/architecture/{design-tokens,accessibility,
  components,spec-inconsistencies}.md, TASKS.md, DEVELOPMENT-STATUS.md
Unchanged (verified): palette and every existing primitive value, Light
  mappings, Dark indicators and -strong fills, package.json and lockfiles,
  component/shell/layout APIs, breakpoints, typography, spacing, backend,
  database, Dockerfiles and ignore files, compose, CI, environment
  templates, ADRs, DESIGN-SYSTEM.md, index.html, app.js, styles.css; ACRS
```

**Database / API / UI:**

```text
Database / API: none. UI: Dark-mode error/info/success/warning text is
slightly lighter (same hues); icons, indicators, fills and Light mode are
unchanged.
```

**Tests:**

```text
Frontend 783 passed (was 684). Backend 139 passed. pnpm check passes.
Headless Chromium verification 1722/1722 (includes the T00-08, T00-09 and
T00-10 suites).
```

**Known Issues:**

```text
Combobox exception unchanged (React Aria aria-hidden while open). DESIGN-
SYSTEM.md does not list derived steps (as for all derived tokens since
T00-06; documented in design-tokens.md). Assistive-technology spot checks
remain for Phase 16/17.
```

**Next:**

```text
Review T00-10A -> push, PR, CI, merge commit -> Phase 00 complete ->
PHASE 01 (T01-01 User Identity Model)
```

---

## 2026-09-30 — T01-00 Architecture Review

**Status:**

```text
COMPLETED
```

**Summary:**

A read-only review of the repository against the specifications and ADRs. It produced the T01 architecture, data model, authentication, RBAC and isolation design, test strategy, a re-sequenced Phase 01 (T01-00 … T01-10) and decisions D1–D22.

The user approved it on 2026-09-30 with two amendments:
- D14: user identity is separated from authentication credentials;
- D10: post-commit email semantics are documented explicitly.

Both are recorded in ADR-0010 and `docs/architecture/backend-foundation.md` §5 and §10.

---

## 2026-09-30 — T01-01 Backend, Database & API Foundation

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

The infrastructure every backend module depends on:
- async SQLAlchemy with asyncpg, and Alembic migrations run as the owner role;
- UUIDv7 identifiers and the column mixins;
- one transaction per request with `SET LOCAL` context, committed before the response;
- the trusted request context;
- the API error envelope;
- redacted JSON logging with request IDs;
- the five realm routers with deny-by-default guards;
- pagination, sorting and schema conventions;
- import-linter layer contracts;
- a PostgreSQL test database in local development and CI.

There are no business tables and no authentication.

**Files:**

```text
Created: backend/alembic.ini, backend/migrations/ (env.py, helpers.py,
  script.py.mako, versions/0001_baseline.py); backend/app/core/{ids,
  context, errors, logging, middleware, schemas, pagination}.py,
  core/db/{base, engine, settings, session}.py; backend/app/api/
  (realms.py, platform, tenant, student, public, webhooks);
  backend/app/modules/__init__.py; backend/tests/{api,security,
  integration}/ and unit tests; database/init/02-test-database.sh;
  scripts/ci/start-test-database.sh; docs/adr/0010-0012;
  docs/architecture/backend-foundation.md
Changed: backend/app/main.py, pyproject.toml, uv.lock, Dockerfile
  (migrations in the image, --no-access-log), tests/conftest.py;
  compose.yaml (migrate service; api gets app/readonly URLs only);
  package.json (db:migrate, db:check, stack:up runs migrate, lint:backend
  runs import-linter, dev:backend --no-access-log); .github/workflows/ci.yml
  (backend job starts PostgreSQL and requires database tests); docs
  (TASKS.md re-baseline, DEVELOPMENT-STATUS.md, spec-inconsistencies,
  repository-structure, ci, runbook, READMEs)
Unchanged (verified): frontend, design tokens, environment templates and
  Settings fields, ADR-0001 … ADR-0008, specification documents,
  index.html, app.js, styles.css; ACRS
```

**Database / API / UI:**

```text
Database: Alembic baseline 0001 (no tables; alembic_version protected).
API: realm routers mounted with no business routes; every authenticated
realm returns 401. UI: none.
```

**Tests:**

```text
Backend 219 passed with the PostgreSQL test database (208 passed + 11
skipped without it). Frontend unchanged (783). Import contracts: 2 kept.
```

**Known Issues:**

```text
The deployed API settings still require MIGRATIONS_DATABASE_URL (T00-04);
the API process should not need owner credentials - follow-up with the
deployment work (compose already withholds them). No readiness endpoint
yet. The CI PostgreSQL step cannot be exercised locally without touching
the developer's mti360 volume (compose pins the project and volume names);
it is verified by actionlint and on the first GitHub run.
```

**Next:**

```text
Review T01-01 -> push, PR, CI (first run of the PostgreSQL step), merge
commit -> T01-02 Audit Foundation
```

---

## 2026-10-01 — T01-02 Audit Foundation

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

The audit foundation (ADR-0013, T01-00 decision D22, locked decisions 1.1–1.9):
- one append-only, mixed-scope `audit_events` table with nullable `tenant_id` and no foreign key;
- database-level append-only enforcement through privileges and triggers;
- the repository's first Row-Level Security policies;
- `write_audit_event` in the request transaction;
- `record_security_event`, buffered per request and flushed in a fresh transaction after the request connection is released;
- metadata validation and redaction.

T01-01 was merged to `main` by PR #14 (`42bc8b1`); its status is corrected to `COMPLETED`.

**Files:**

```text
Created: backend/app/core/audit/{__init__, events, metadata, models,
  writer, security}.py; backend/migrations/versions/0002_audit_events.py;
  backend/tests/integration/test_audit_foundation.py;
  backend/tests/unit/test_audit_contract.py; docs/adr/0013-audit-events.md
Changed: backend/app/api/realms.py (guard = function-scoped yield
  dependency with the security-event scope); backend/app/core/db/session.py
  (context_transaction); backend/migrations/env.py (CORE_MODEL_MODULES);
  backend/tests/integration/test_database_foundation.py (head derived, no
  fixed "0001"); docs (backend-foundation §3/§4/§10/§12, security §11,
  tenancy, repository-structure, runbook, spec-inconsistencies INC-35,
  docs/README ADR index); TASKS.md; DEVELOPMENT-STATUS.md
Unchanged (verified): frontend, dependencies (pyproject.toml, uv.lock),
  compose, CI workflow, database/init, environment templates, ADR-0001 …
  ADR-0012, specification documents, index.html, app.js, styles.css; ACRS
```

**Database / API / UI:**

```text
Database: migration 0002 (audit_events, constraints, 3 indexes, grants,
2 triggers + 1 function, RLS with 3 policies). API: no new routes; the
realm guard now also flushes security events. UI: none.
```

**Tests:**

```text
Backend 307 passed with the PostgreSQL test database and
REQUIRE_DATABASE_TESTS=1 (258 passed + 49 skipped without it). Frontend
unchanged. Import contracts: 2 kept.
```

**Known Issues:**

```text
No producers yet (authentication and administration arrive in T01-04 …
T01-08). A failed security-event flush loses those events (logged; no
outbox until the first background-job task). Support session, campus, IP
and result fields are deferred (INC-35). Audit retention needs a reviewed
owner-level migration path (the triggers block deletion for every role).
```

**Next:**

```text
Review T01-02 -> push, PR, CI, merge commit -> T01-03 Tenancy Core
```

---

## 2026-10-02 — T01-03 Tenancy Core

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

The tenancy core (ADR-0014; T01-03 locked decisions, D15):
- `tenants` (global registry) and `campuses` (the first tenant-owned table) in migration `0003`, without hard delete;
- Row-Level Security: realm-agnostic `tenant_id = app.tenant_id` on tenant-owned tables, realm-aware on `tenants`;
- `TenantScopedMixin` and the composite foreign-key helper;
- the automatic ORM tenant filter and the tenant-scoped repository, both failing closed without a trusted tenant;
- `system_context` for trusted work outside HTTP;
- the tenant lifecycle rules for T01 and the status access policy.

**Files:**

```text
Created: backend/app/core/tenancy/{__init__, context, filter, mixins,
  repository, system}.py; backend/app/modules/tenants/{__init__, domain,
  models}.py; backend/app/modules/institute/{__init__, models}.py;
  backend/migrations/versions/0003_tenancy_core.py;
  backend/tests/integration/test_tenancy_{schema, isolation}.py;
  backend/tests/unit/test_tenancy_{models, core, domain}.py;
  docs/adr/0014-tenancy-core.md
Changed: backend/app/core/context.py (context_scope);
  backend/app/core/db/session.py (session.info context, session_context);
  backend/migrations/script.py.mako (checklist); docs (backend-foundation,
  tenancy, security, repository-structure, spec-inconsistencies, README);
  TASKS.md; DEVELOPMENT-STATUS.md
Unchanged (verified): frontend, dependencies (pyproject.toml, uv.lock),
  compose, Dockerfiles, CI workflow, database/init, migrations 0001/0002,
  app/core/audit, app/api, ADR-0001 … ADR-0013, specification documents,
  index.html, app.js, styles.css; ACRS
```

**Database / API / UI:**

```text
Database: migration 0003 (2 tables, 7 constraints, 4 indexes, grants,
RLS with 6 policies). API: none. UI: none.
```

**Tests:**

```text
Backend 410 passed with the PostgreSQL test database and
REQUIRE_DATABASE_TESTS=1 (311 passed + 99 skipped without it). pnpm check
passed (frontend 783 tests, build). Import contracts: 2 kept. CI not run.
```

**Known Issues:**

```text
No platform write path into tenant-owned rows (INC-39, T01-07) and no
unscoped() block (INC-38). Campus status, address, contact and timezone are
deferred (INC-40, T01-08). T01-04 must let a signed-in user list the
tenants of their memberships before a tenant is active (tenants RLS reads
only the trusted tenant). Test tenants accumulate in the shared test
database (no DELETE), as audit rows do.
```

**Next:**

```text
Review T01-03 -> push, PR, CI, merge commit -> T01-04 Tenant Identity &
Authentication
```

---

## 2026-10-02 — T01-04 Tenant Identity & Authentication

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

The tenant authentication backend (ADR-0015; decisions D01–D19; UI contract frozen in `30511bc`):
- seven identity tables with Row-Level Security, reached before sign-in only through equality-matched `SET LOCAL` lookup keys;
- sign-in with generic failures, dummy-hash timing, Redis rate limits and a database lockout;
- sessions stored as HMACs and re-validated on every request, with institute and campus selection per D04;
- password reset and invitations per D19, with email after commit and response;
- CSRF tokens on session routes and a same-origin check on anonymous routes.

T01-03 was merged to `main` by PR #19 (`f602631`); its status is corrected to `COMPLETED` (D18).

**Files:**

```text
Created: backend/app/modules/identity/{__init__, domain, tokens,
  passwords, lookup, models, repository, service, schemas, router, events,
  templates}.py and data/common-passwords.{txt,LICENSE};
  backend/app/core/{net, ratelimit}.py; backend/app/integrations/
  {__init__, email/{__init__, sender, smtp, fake}}.py;
  backend/migrations/versions/0004_identity_authentication.py;
  backend/tests/identity_support.py; tests/integration/test_{identity_
  schema, authentication_api, session_recovery_api, rate_limiting}.py;
  tests/unit/test_{identity_rules, email_integration}.py;
  tests/security/test_identity_boundaries.py; docs/adr/0015-identity-
  authentication.md
Changed: backend/app/api/{realms, tenant}.py; backend/app/main.py;
  backend/app/core/{config, context, errors, middleware}.py;
  backend/app/core/tenancy/mixins.py (optional FK name);
  backend/.env.example; backend/pyproject.toml, uv.lock; compose.yaml;
  scripts/ci/start-test-database.sh; .github/workflows/ci.yml (step names);
  tests (conftest Redis fixture, settings, CI script, API conventions,
  T01-03 schema/model tests scoped to T01-03 objects); docs
  (identity-authentication, backend-foundation, security, tenancy,
  environments, repository-structure, runbook, spec-inconsistencies,
  README); TASKS.md; DEVELOPMENT-STATUS.md
Unchanged (verified): frontend, frozen UI contract, migrations 0001-0003,
  database/init, ADR-0001 … ADR-0014, specification documents, marketing
  site; ACRS
```

**Database / API / UI:**

```text
Database: migration 0004 (7 tables, RLS with 21 policies, grants). API:
9 routes (6 under /api/v1/auth, 3 under /api/v1/session). UI: none
(T01-09).
```

**Tests:**

```text
Backend 538 passed with the PostgreSQL test database, Redis and
REQUIRE_DATABASE_TESTS=1 (368 passed + 170 skipped without them). pnpm
check passed (frontend 783 tests, build). Import contracts: 2 kept.
gitleaks: no leaks. CI not run.
```

**Known Issues:**

```text
The approved 10k blocklist adds little beyond the 12-character minimum
(INC-42). Sign-in security events carry no principal or tenant (anonymous
request; the user is the target, D13). Each authenticated request runs two
short extra transactions for session re-validation (measure before caching).
Invitation creation belongs to T01-07/T01-08 (only system fixtures create
invitations now). Sessions and tokens are never deleted (retention later).
```

**Next:**

```text
Review T01-04 -> push, PR, CI (PostgreSQL + Redis), merge commit -> T01-05
Authorization & RBAC
```

---

## 2026-10-02 — T01-05 Authorization & RBAC

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

The authorization backend (ADR-0016; locked decisions D-B1 … D-B4; UI contract frozen in `3372c32`):
- the T01 permission catalogue, declared in code and migrated to a read-only table;
- tenant system roles, immutable in the database (RLS and triggers), plus custom roles and multiple roles per membership;
- effective permissions (union; tenant-wide permissions only with all-campus access) resolved with the session and exposed in it;
- `authorize` and `require_permission` with 401/403/404 semantics, and route coverage with reviewed exemptions;
- the role administration service (no escalation, audit), with its API in T01-08.

**Files:**

```text
Created: backend/app/core/authz/{__init__, registry, engine,
  dependencies}.py; backend/app/api/coverage.py; backend/app/modules/
  access/{__init__, models, permissions, catalog, templates, repository,
  service, events}.py; backend/app/modules/audit/{__init__,
  permissions}.py; backend/app/modules/platform_identity/{__init__,
  permissions, roles}.py; backend/app/modules/{identity, institute,
  tenants}/permissions.py; backend/migrations/versions/
  0005_authorization_rbac.py; backend/tests/integration/test_{rbac_schema,
  permission_sync, session_permissions, authorization_api,
  access_service}.py; backend/tests/unit/test_authz_{registry,
  engine}.py; backend/tests/security/test_{route_coverage,
  authorization_boundaries}.py; docs/adr/0016-authorization-rbac.md;
  docs/architecture/authorization.md
Changed: backend/app/core/context.py; backend/app/api/realms.py;
  backend/app/modules/identity/{service, schemas, router}.py;
  backend/tests/identity_support.py (roles in the test world); docs
  (security, tenancy, backend-foundation, repository-structure, README);
  TASKS.md; DEVELOPMENT-STATUS.md
Unchanged (verified): frontend, frozen UI contract, migrations 0001-0004,
  database/init, ADR-0001 … ADR-0015, specification documents, marketing
  site; ACRS
```

**Database / API / UI:**

```text
Database: migration 0005 (4 tables, RLS with 11 policies, 2 triggers,
grants). API: no new routes; the session response gains permissions and
roles. UI: none (T01-09).
```

**Tests:**

```text
Backend 644 passed with the PostgreSQL test database, Redis and
REQUIRE_DATABASE_TESTS=1 (415 passed + 229 skipped without them). pnpm
check passed (frontend 783 tests, build). Import contracts: 2 kept.
gitleaks: no leaks. CI not run.
```

**Known Issues:**

```text
Platform role assignment (platform_user_roles) waits for platform users
(T01-06). Role administration has no API until T01-08, and tenant
provisioning (T01-07) will call clone_system_roles. Existing members have
no roles until assigned (migration 0005 assigns none, by design). Feature
entitlements are not checked (Phase 15). Session resolution runs one more
query per authenticated request (role permissions).
```

**Next:**

```text
Review T01-05 -> push, PR, CI (PostgreSQL + Redis), merge commit -> T01-06
Platform Identity & MFA
```

---

## 2026-10-03 — T01-06 Platform Identity & MFA

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

Platform identity and MFA (ADR-0017; locked decisions D6-1 … D6-5):
- a separate platform realm with its own users, credentials, roles, sessions and Row-Level Security;
- mandatory TOTP plus recovery codes for platform users, behind an MFA-pending session;
- step-up for the four D6-5 permissions in `authorize()`;
- platform password reset and the lost-MFA reset capability;
- optional tenant MFA on the existing identity model;
- the `create-platform-admin` bootstrap and break-glass CLI.

**Tests:**

```text
Backend 729 passed with the PostgreSQL test database, Redis and
REQUIRE_DATABASE_TESTS=1 (439 passed + 290 skipped without them). pnpm
check passed (frontend 783 tests, build). Docker smoke test passed.
gitleaks: no leaks. CI not run.
```

**Known Issues:**

```text
The MFA reset has no route until T01-07. No screens until T01-09. No key
re-encryption job. The locked decision record platform-identity.md is on
docs/T01-06-platform-identity-decisions and merges separately.
```

**Next:**

```text
Review T01-06 -> PR, CI (PostgreSQL + Redis), merge commit -> T01-07
Platform Administration Foundation (API)
```

---

## 2026-10-03 — T01-07 Platform Administration Foundation (API)

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

Platform administration API (ADR-0018; locked decisions D7-1 … D7-10):
- tenant provisioning in one narrow provisioning transaction (INC-39 resolved);
- tenant list, detail, suspension (revokes the institute's sessions) and reactivation;
- platform user directory, invitations, role changes, suspension and reactivation, MFA reset route;
- self-protection and the last active guardian;
- platform audit read.

**Tests:**

```text
Backend 772 tests (was 729): 329 PostgreSQL/Redis integration tests (was
290) with REQUIRE_DATABASE_TESTS=1; without the database and Redis variables
443 passed, 329 skipped. New: administration schema/RLS 8, tenants API 13,
platform users API 15, audit API 3, administration boundaries 4. Migration
head 0007. ruff, ruff format, mypy (strict), import-linter (2 kept): pass.
pnpm check (frontend 783 tests and build included): pass. API image build +
docker smoke test: pass. Compose config: valid. gitleaks (full history): no
leaks. Negative controls: without the suspension key 1 test fails; without
self-protection 2 tests fail. No frontend changes. CI not run.
```

**Known Issues:**

```text
No provisioning idempotency key (T02-12). The platform user directory has no
MFA or last sign-in columns. Tenant audit readers will see provisioning
events unless T01-08 filters them. No screens until Phase 02.
```

**Next:**

```text
Review T01-07 -> PR, CI (PostgreSQL + Redis), merge commit -> T01-08
Tenant Administration Foundation (API)
```

---

## 2026-10-03 — T01-08 Tenant Administration Foundation (API)

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

Tenant administration API (ADR-0019; locked decisions D8-1 … D8-4):
- member invitations through the narrow invitee key, with initial roles and campus scope;
- the member lifecycle (suspend, reinstate, revoke, re-invite) without session revocation;
- self-protection and the last active owner;
- roles, the permission catalogue, campuses and the institute summary;
- tenant audit read limited to tenant-realm events;
- the development seed (D16).

**Tests:**

```text
Backend 816 tests (was 772): 363 PostgreSQL/Redis integration tests (was
329) with REQUIRE_DATABASE_TESTS=1; without the database and Redis variables
453 passed, 363 skipped. New: members API 19, roles/campuses/institute API 7,
tenant audit API 3, tenant administration schema/RLS 4, development seed 1
(+ 7 unit), tenant administration boundaries 3. Migration head 0008 (round
trip tested). ruff, ruff format, mypy (strict), import-linter (2 kept): pass.
Negative controls: without self-protection or the last-owner count, 3 member
tests fail. No frontend changes (frontend checks not run). CI not run.
```

**Known Issues:**

```text
Campus status and archival are undefined (INC-40). Removed campus rows stay
in membership_campuses (no DELETE, D16). No screens until Phase 03.
```

**Next:**

```text
Review T01-08 -> PR, CI (PostgreSQL + Redis), merge commit -> T01-09
Frontend Authentication & Session Integration
```

---

## 2026-10-07 — T01-10 Security Verification Gate

**Status:**

```text
READY_WITH_D18_DEFERRED
```

**Summary:**

The T01 security gate reviewed realms, tenancy, RLS and grants in every
migration, authentication, authorization, MFA, audit, the frontend proxy and
gate, and secret handling across T01-01 … T01-09C, and ran every available
automated check. One genuine defect was found and fixed: the CI gitleaks
scan would have failed on three synthetic fixtures in the T01-09B/C leak-check
tests (remediation f55ff50 and 71f3d87: exact path-and-value allowlist and
self-test cases). Stale T01-06/07/08 statuses were corrected. No BLOCKER, HIGH or
MEDIUM finding remains.

**Tests:**

```text
Frontend 1243/1243; backend 454 passed / 363 integration skipped locally
(passed in CI on main); all lint, type, import, lock, build and secret checks
pass. D18 Chromium journeys not run.
```

**Next:**

```text
Push feat/T01-09B-platform-identity-mfa-ux -> PR -> CI (incl. secrets and
PostgreSQL integration) -> merge commit; run the D18 Chromium journeys in a
suitable environment -> T01 close -> Phase 02
```

---

## 2026-10-07 — T01-09C Tenant MFA UX

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

Completes D9B-9: tenant members can turn two-step verification on and off
themselves on the personal Sign-in security page (/app/account/security,
account menu; D9C-1), on the existing T01-06 tenant endpoints. Set-up starts
only on an explicit press, shows the shared setup steps and the recovery
codes once; turning off needs a current authenticator code; the server
session is re-read after every change. The tenant sign-in MFA step is
unchanged and gained tests. Platform components were shared, not copied.
No backend change.

**Tests:**

```text
Frontend 1243 tests (was 1216), 3 new test files; prettier, eslint, tsc and
next build pass. D18 Chromium journeys and CI not run.
```

**Known Issues:**

```text
- No tenant recovery-code count or regeneration endpoint (BG-T1); the
  recovery-codes copy explains turning MFA off and on to get new codes.
- No tenant step-up (BG-T2) and no institute MFA policy (BG-T3).
- The page location (D9C-1) is a new personal route: no earlier UI
  contract placed tenant MFA anywhere.
```

**Next:**

```text
Review T01-09B + T01-09C -> PR, CI -> merge commit -> T01-10
```

---

## 2026-10-07 — T01-09B Platform Identity & MFA UX

**Status:**

```text
READY_FOR_REVIEW
```

**Summary:**

The T01-09B readiness review froze the platform identity and MFA UX
contract (B1 resolved; D9B-1 … D9B-12; D9B-8 and D9B-9 accepted). T01-09B
implements it on the T01-09A foundation: the platform authentication pages
(PLAT-01, PLAT-02, PAUTH-01 … PAUTH-06), MFA set-up with one-time recovery
codes, the guarded platform console with permission-aware navigation,
reactive step-up (PAUTH-07) and a partial PLAT-52 Sign-in security with
recovery-code regeneration. The proxy now forwards only the called realm's
session cookie. Tenant MFA enrolment is deferred to T01-09C. No backend
change.

**Tests:**

```text
Frontend 1216 tests (was 1058), 9 new test files; prettier, eslint, tsc and
next build pass. D18 Chromium journeys and CI not run.
```

**Known Issues:**

```text
- Backend limitations kept as documented (contract §14): no read of an
  MFA-pending session (reload restarts sign-in); TOTP issuer "MTI 360" in
  both realms; enrolment shares the fixed 5-minute pending window; step-up
  accepts TOTP only; no signed-in password change, self-service
  re-enrolment or session-list endpoints.
- Light/Dark contrast and responsive layout verified structurally in jsdom
  (semantic tokens, class contracts, axe), not in a browser.
- A stale, git-ignored .next/dev/types folder from an earlier local
  `next dev` run (2026-10-03) referenced the moved platform page and broke
  tsc / next build; it was moved aside (not deleted) during verification.
```

**Next:**

```text
Review T01-09B -> PR, CI -> merge commit -> T01-09C (tenant MFA enrolment)
-> T01-10 Security Verification Gate
```

---

## 2026-10-04 — T01-09A Frontend Tenant Authentication & Session

**Status:**

```text
COMPLETED (merged by PR #30, merge commit 2af531b)
```

**Summary:**

T01-09 is split after the readiness review (blocker B1, option b). T01-09A
implements the tenant half against the frozen T01-04 and T01-05 UI
contracts: the same-origin proxy with browser-address forwarding, the API
client and session helpers, the tenant authentication screens on the T16
template including tenant MFA verify and recovery, the guarded /app shell
with institute and campus controls, the session account menu, permission-
aware navigation, AUTHZ-01 / RESOURCE-01 / RESOURCE-02 / DASH-01 and the
T01-05 error matrix. No backend change.

**Tests:**

```text
Frontend 1058 tests (was 783), 19 new test files; prettier, eslint, tsc and
next build pass. D18 Chromium journeys and CI not run.
```

**Known Issues:**

```text
- Tenant MFA verify/recovery UX has no frozen contract (AUTH-04 is
  "designed with T01-06" in UI-SCREENS.md but T01-06 produced none; T01-04
  §2.2 excludes it). T01-09A ships a minimal step inside /login because
  sign-in returns mfa_required; its UX is a B1 item for the T01-09B addendum.
- The browser address is the TRUSTED_PROXY_HOPS-th X-Forwarded-For entry
  from the right (frontend setting, default 0). Deployments must set it to
  the real number of proxies (2 for Cloudflare + reverse proxy); with 0 and
  a directly reachable server, a client-supplied header is kept by Next.js.
- Light/Dark contrast and responsive layout were verified only structurally
  in jsdom (semantic tokens, class contracts), not in a browser.
```

**Next:**

```text
Review T01-09A -> commit -> PR, CI -> merge commit; freeze the platform/MFA
UX addendum (B1) -> T01-09B
```

---

# 40. NEXT TASK

The next step is:

```text
R1 — 02-C close-out (approved 2026-10-28) on feat/platform-tenant-management:
the user's browser checks of PLAT-04/05/06 and ADMIN-03 … ADMIN-07 (four
widths; Light, Dark and System); the invite → accept → roles/campuses journey
on the AMET test tenant, with Mailpit; fixes for verified defects; then an
approved commit plan and a PR. Browser verification is not recorded as
complete until the user has run it.
Earlier next step, now done: T01-09B/C and the T01-10 commits were merged by
PR #31 (9009db5). The D18 Chromium journeys are still deferred.
```

The completed-task description below is retained for reference.

```text
T00-01 — Repository Structure
```

### Objective

Establish the actual MTI 360 repository structure and verify the existing project environment before implementation begins.

### Required Actions

1. Inspect the repository.
2. Inspect existing files.
3. Inspect Git status.
4. Identify existing application code, if any.
5. Determine current frontend/backend structure.
6. Compare actual repository against `ARCHITECTURE.md`.
7. Do not delete or overwrite existing work.
8. Propose required structural changes.
9. Implement only after understanding the existing state.
10. Update this document after verification.

---

# 41. NEXT DEVELOPMENT SEQUENCE

After `T00-01`:

```text
T00-02 Development Environment
        ↓
T00-03 Docker
        ↓
T00-04 Environment Configuration
        ↓
T00-05 CI
        ↓
T00-06 Design Tokens
        ↓
T00-07 Components
        ↓
T00-08 Application Shell
        ↓
T00-09 Responsive Foundation
        ↓
T00-10 Accessibility
        ↓
PHASE 01
```

---

# 42. HOW CLAUDE CODE MUST UPDATE THIS FILE

After completing a task:

### 1. Update task status

Example:

```text
T00-01
Status: COMPLETED
```

### 2. Update phase count

Example:

```text
1 / 10 tasks
```

### 3. Update overall completion

Only use a meaningful calculation based on actual completed work.

### 4. Add development log entry

Record:

- date
- task
- summary
- files
- tests
- verification
- known issues

### 5. Update blockers

Remove resolved blockers.

### 6. Update next task

Identify the next executable task from `TASKS.md`.

---

# 43. STATUS INTEGRITY RULE

Claude Code must never mark a task:

```text
COMPLETED
```

unless the task's required acceptance criteria and verification have been satisfied.

For example:

```text
Code exists
≠
Feature complete
```

and:

```text
UI exists
≠
Feature complete
```

and:

```text
Tests exist
≠
Tests pass
```

---

# 44. VERIFICATION RULE

When recording verification, use factual statements.

Good:

```text
Backend unit tests: 42 passed
API integration tests: 18 passed
Build: passed
```

Bad:

```text
Looks good.
Should work.
Probably production-ready.
```

---

# 45. BLOCKER RULE

When a task is blocked, record:

```text
Task:
Txx-xx

Status:
BLOCKED

Blocker:
...

Impact:
...

Required Resolution:
...

Can Parallel Work Continue?
YES / NO
```

---

# 46. NO FALSE PROGRESS

Do not count:

- generated placeholder files
- mock screens
- unconnected UI
- fake API responses
- incomplete components

as completed production functionality.

Prototype work may be recorded separately.

---

# 47. PROTOTYPE STATUS

If prototype work is created, track it separately:

```text
Prototype:
YES

Production Ready:
NO
```

This prevents prototype progress from being confused with production progress.

## Current Prototypes

### PROTO-01 — MTI 360 Marketing Website

```text
Files:            index.html, app.js, styles.css (repository root)
Baseline tag:     marketing-site-v1
Prototype:        YES
Production Ready: NO
```

**Reason:**

- The demo-request form is non-functional: it shows a success message without sending data anywhere.
- It is a marketing prototype for MTI 360 itself — **not** the MTI 360 application and **not** the Tenant Public Website (ADR-0003).

It does not count toward any product phase, screen or task completion. Changes are made only through the Marketing Website Track (`MKT-*`) in `TASKS.md`.

---

# 48. SCREEN COMPLETION RULE

A screen can be marked implemented only when:

```text
[ ] Correct screen ID
[ ] Correct route
[ ] Correct persona
[ ] Correct permissions
[ ] Correct data source
[ ] Correct API integration
[ ] Correct page template
[ ] Correct design-system usage
[ ] Loading state
[ ] Empty state
[ ] Error state
[ ] Responsive behavior
[ ] Accessibility
```

where applicable.

---

# 49. FEATURE COMPLETION RULE

A feature can be considered complete only when its major layers are complete:

```text
Database
+
Backend
+
API
+
Authorization
+
Frontend
+
Testing
+
Observability
```

---

# 50. RELEASE READINESS STATUS

At any point, maintain this summary:

| Area | Status |
|---|---|
| Core Functionality | NOT_STARTED |
| Security | NOT_STARTED |
| Multi-Tenancy | NOT_STARTED |
| Performance | NOT_STARTED |
| Accessibility | NOT_STARTED |
| Observability | NOT_STARTED |
| AI Safety | NOT_STARTED |
| Backup / Recovery | NOT_STARTED |
| Production Infrastructure | NOT_STARTED |
| Release Validation | NOT_STARTED |

---

# 51. FINAL RELEASE GATE

MTI 360 must not be considered production-ready until:

```text
[ ] Core workflows work
[ ] Tenant isolation verified
[ ] Authorization verified
[ ] Critical security tests pass
[ ] Database migrations verified
[ ] Backup verified
[ ] Restore verified
[ ] Monitoring operational
[ ] Error handling verified
[ ] Critical E2E tests pass
[ ] Performance reviewed
[ ] Accessibility reviewed
[ ] AI guardrails reviewed
[ ] Communication integrations verified
[ ] Billing verified
[ ] Documentation complete
```

---

# 52. MASTER STATUS SUMMARY

```text
MTI 360

Specification
████████████████████ 100%

Architecture
████████████████████ 100%

Design Definition
████████████████████ 100%

Implementation
░░░░░░░░░░░░░░░░░░░░ 0%

Testing
░░░░░░░░░░░░░░░░░░░░ 0%

Security Verification
░░░░░░░░░░░░░░░░░░░░ 0%

Production Readiness
░░░░░░░░░░░░░░░░░░░░ 0%
```

> The specification percentages represent the current documentation baseline, not software implementation progress.

---

# 53. FINAL PRINCIPLE

`DEVELOPMENT-STATUS.md` must always answer five questions:

```text
1. Where are we?
2. What has actually been completed?
3. What is being worked on?
4. What is blocking progress?
5. What should Claude Code do next?
```

If those five questions cannot be answered from this document, update it.

---

# 54. END STATE

When MTI 360 reaches production:

```text
DEVELOPMENT-STATUS.md
        ↓
Accurately reflects
        ↓
Actual implementation
        ↓
Actual verification
        ↓
Actual production readiness
```

It must never become a stale checklist.

---

**MTI 360**

**Acquire Students. Simplify Operations. Grow Your Institute.**