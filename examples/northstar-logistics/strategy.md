---
# Invented example company; all figures and scenarios are synthetic and illustrative only.
status: approved
period: "2027"
domains: [it, data, cybersecurity, ai]
owner: Operations director
public-ok: true
---
> **Invented example company; all figures and scenarios are synthetic and illustrative only.**

# Northstar Logistics · 2027 technology strategy

## 1. Context and baseline

Six depots want faster, reliable answers about late shipments. The [confirmed brief](company-brief.yaml) leaves 12 engineer-weeks for change.

| Domain | Starting point |
|---|---|
| IT | Two [htmx](https://htmx.org/docs/) web apps behind [Cloudflare](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/) at the edge. |
| Data | PostgreSQL shipment events disagree on arrival times. |
| Cybersecurity | [Keycloak](https://www.keycloak.org/documentation) sign-in, [OpenBao](https://openbao.org/docs/secrets/databases/) secrets and [Wazuh](https://wazuh.com/) as SIEM. Support access still outlives some shifts. |
| AI | A read-only assistant drafts replies. A dispatcher checks and sends each one. |

The [four factors](environment.md) selected on 2026-12-30 change the rollout.

- [Fact] [PostgreSQL](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) normally exempts table owners from row policies. Test with the support reader.
- [Fact] [OpenBao](https://openbao.org/docs/secrets/databases/) supports dynamic database credentials. Pilot expiry at one depot.
- [Fact] [Cloudflare](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/) normally excludes HTML and JSON from cache. Check dispatch overrides before changing the event feed.
- [Fact] [OWASP describes how external content can influence a model](https://genai.owasp.org/llmrisk/llm01-prompt-injection/). Test imported shipment notes before widening access.

## 2. Diagnosis

Conflicting timestamps slow dispatch. Incomplete logs make it hard to investigate a wrong answer. The [five checks](diagnosis.md) point to one policy. Verify the feed and the access trail before testing faster replies.

## 3. Unified priorities and cross-domain decisions

Adopt [package A](options.md). Reconcile events (P1), limit depot access (P2), reconstruct lookups (P3) and shorten reviewed replies (P4).

- **Data and IT vs Cybersecurity.** Support wants permanent access to diagnose delays. Use expiring, depot-scoped access and test a denied lookup before P1 goes live.
- **Cybersecurity vs Data.** Investigators need an audit trail. Send actor, event ID and decision to Wazuh while keeping shipment text out of logs.
- **AI depends on P1–P3.** Dispatch accepts a later pilot. A failed isolation or replay test keeps the assistant on synthetic cases.

## 4. Initiatives and traceability

The [priority records](traceability.yaml) give all artifact IDs. The [catalog](../../catalogs/mess-systems-index.yaml) pins their source files.

| Priority and owner | First step | Evidence and implementation |
|---|---|---|
| P1 · Data lead | Replay 100 exceptions through a consistency check. | [Baseline](company-brief.yaml) · [M-DATA-MGT](https://github.com/mess-systems/capabilities/blob/9cf797a7a06526eedb40a46949f7427bab17e4bc/processes/it-governance-itsm/data-management/requirements-module.yaml) · [T-DATA-002](https://github.com/mess-systems/requirements/blob/9541b5891ac1a07dcc8c93a05bca6aa202750209/catalog/data/T-DATA-002.md) |
| P2 · Identity lead | Test expiry and cross-depot denial for one support role. | [Reader constraints](environment.md) · [data-sql-access](https://github.com/mess-systems/blueprints/blob/939226ee0307cebb5478096c215e85419830fde6/data-sql-access/README.ru.md) |
| P3 · Security lead | Match ten lookups to actor and event ID. | [Audit](diagnosis.md) · [Wazuh radar card](https://github.com/mess-systems/tech-radar/blob/f1642d919950432c847bbbfd5eb8d2bdc72b897b/technologies/wazuh.md) · GAP-003 |
| P4 · Dispatch lead | Compare manual and assisted replies on the same night shifts. | [Pilot economics](options.md#pilot-economics) · [AI value model](https://github.com/mess-systems/ai-value-model/blob/a45be23f5188415df34c27809c1dc27b1ef743ba/data/inputs.yaml) |

## 5. Outcome metrics

The operations director approved all four year-end targets and the quarterly review schedule on 2026-12-30.

| ID | Outcome | Baseline | Target |
|---|---|---:|---:|
| P1 | Conflicting timestamps per 100 exceptions | 18 | 4 |
| P2 | Support sessions with expiring credentials | 40% | 100% |
| P3 | Reconstructable lookups per ten sampled | 6 | 10 |
| P4 | Median minutes per exception, including review | 12 | 9 |

## 6. Assumptions and gap register

[Assumption] The pilot sample represents peak shifts. In Q1, repeat it at night and reconcile time reuse and costs with [the estimate](options.md#pilot-economics).

| Gap | Priority | Action from the [register](gaps.yaml) | Severity |
|---|---|---|---|
| GAP-001 | P1 | Finance to value time per correction. | Medium |
| GAP-002 | P2 | Finance to price provisioning and interruptions. | Low |
| GAP-003 | P3 | Security to document and test a Wazuh replay design for the blueprint catalog. | High |
| GAP-004 | P3 | Finance to compare retention cost with hours saved. | Medium |

## 7. Explicit non-goals

No interface rewrite within the capacity limit. No automated replies, shipment changes or broader AI rollout while isolation and economics are under review.

## 8. Review cadence and sources

At the end of March, June, September and December, Operations reviews the four samples with their owners, checks [open gaps](gaps.yaml) and records a continue, change or stop decision. Reopen the [option choice](options.md) if the pilot misses its target or fails an isolation test. Refresh [external sources](environment.md) before the December planning review.
