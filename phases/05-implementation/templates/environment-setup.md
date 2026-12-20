# Development Environment Setup Guide: {{PROJECT}}

[English](environment-setup.md) | [日本語](environment-setup.ja.md)

| Item | Value |
|---|---|
| Document ID | {{PROJECT}}-IMP-003 |
| Version | 0.1 |
| Status | Draft / In Review / Approved |
| Author | |
| Reviewers | |
| Approver | |
| Last updated | YYYY-MM-DD |

## Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | | Initial draft |

## 1. Purpose

> 📝 **Guidance:** A new team member should be able to build, run, and test the system locally in less than one working day using only this guide. Prefer scripts and containers over manual steps. Ask every new member to fix anything in this guide that was wrong or unclear.

## 2. Environment Overview

```mermaid
flowchart LR
    L["Local<br/>(developer PC)"] -->|"Pull request"| CI["CI"]
    CI -->|"Merge to main"| DEV["DEV<br/>(shared development)"]
    DEV -->|"Promote build"| IT["IT / STG<br/>(integration and system test)"]
    IT -->|"Release approval"| PRD["PRD<br/>(production)"]
```

| Environment | Purpose | Data | Deployed by | Access |
|---|---|---|---|---|
| Local | Development and unit test | Synthetic seed data | Developer | Developer |
| DEV | Shared development, smoke tests | Synthetic | CI on merge to `main` | Project members |
| IT / STG | Integration, system, performance tests | Masked or synthetic | CI/CD on approval | Project members, testers |
| PRD | Production | Real | CD with release approval | Ops only (break-glass for others) |

> 📝 **Guidance:** Never copy unmasked production personal data into non-production environments.

## 3. Prerequisites

| Item | Version | Notes |
|---|---|---|
| OS | macOS 14+, Windows 11 (WSL2), Ubuntu 22.04+ | |
| Git | 2.40+ | Configure name, email, and commit signing if required |
| Container runtime | {{CONTAINER_RUNTIME}} | For local DB and dependencies |
| Language runtime | {{RUNTIME_VERSION}} | Managed by a version manager; version pinned in the repository |
| IDE | Any; recommended settings in `.editorconfig` and `{{IDE_CONFIG}}` | |

## 4. Accounts and Access

| Access | How to request | Approver | Lead time |
|---|---|---|---|
| Source repository | Access request ticket | Tech Lead | 1 day |
| CI system | Granted with the repository | — | — |
| DEV environment | Access request ticket | Ops | 2 days |
| Secret manager (dev scope) | Access request ticket | Security | 2 days |
| Issue tracker and chat | Onboarding checklist | PM | 1 day |

## 5. Setup Steps

### 5.1 Clone and Bootstrap

```bash
git clone {{REPOSITORY_URL}}
cd {{REPOSITORY_NAME}}
./scripts/bootstrap.sh   # installs tools, git hooks, and dependencies
```

### 5.2 Configure Local Settings

```bash
cp .env.example .env.local
# Fill in values from the secret manager (dev scope). Never commit .env.local.
```

| Variable | Description | Example / source |
|---|---|---|
| `DATABASE_URL` | Local database connection | `postgres://app@localhost:5432/app` |
| `PAYMENT_API_BASE_URL` | Payment gateway stub | `http://localhost:8081` |
| `PAYMENT_API_KEY` | Sandbox key | Secret manager: `dev/payment/api-key` |

### 5.3 Start Dependencies and Run

```bash
docker compose up -d db stub-payment
./scripts/db-migrate.sh && ./scripts/db-seed.sh
./scripts/run.sh
```

### 5.4 Verify

| Check | Command | Expected result |
|---|---|---|
| Unit tests | `./scripts/test.sh` | All tests pass |
| Lint | `./scripts/lint.sh` | No errors |
| Health check | `curl http://localhost:8080/health` | `{"status":"UP"}` |

## 6. Test Data

- Seed data is version-controlled under `db/seed/` and contains no real personal data.
- Test users and roles are listed in `db/seed/README` (fictitious data only).

## 7. Tooling Configuration

| Tool | Configuration file | Notes |
|---|---|---|
| Formatter | `{{FORMATTER_CONFIG}}` | Runs on pre-commit |
| Linter | `{{LINTER_CONFIG}}` | Runs on pre-commit and CI |
| Git hooks | `{{HOOKS_CONFIG}}` | Format, lint, secret scan |
| Editor | `.editorconfig` | UTF-8, LF, final newline |

## 8. Troubleshooting

| Symptom | Cause | Resolution |
|---|---|---|
| Port 5432 already in use | Another local database running | Stop it or change `DB_PORT` in `.env.local` |
| Migration fails on startup | Local DB schema older than repository | Run `./scripts/db-reset.sh` (local only) |
| Pre-commit hook blocks commit | Secret detected | Remove the secret, rotate it if it was ever pushed |

## 9. Offboarding

- Revoke repository, environment, and secret manager access on the last working day.
- Rotate any shared credentials the member had access to.
