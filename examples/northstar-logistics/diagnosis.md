> **Invented example company; all figures and scenarios are synthetic and illustrative only.**

# Northstar Logistics · Why delay calls take so long

The [brief](company-brief.yaml) and [four external factors](environment.md) lead to five checks.

| Check | Observation | Consequence |
|---|---|---|
| Operations | Dispatchers compare two timestamps in 18 of 100 exceptions. | A faster draft can still quote the wrong arrival. |
| Cross-domain coordination | Depot codes in the dispatch app and support roles use different scopes. | A reader can request the wrong depot. Data and IT need one access rule before AI can read the feed. |
| Management and independent audit | Operations reserves 12 engineer-weeks for change. Security replayed ten lookups against Wazuh and reconstructed six despite a green service report. | Reserve time for replay tests in CI before adding pilot users. |
| External sensing and adaptation | IT checks edge changes monthly. Nobody turns new AI threat reports into pilot tests. | Security will review advisories and applicable rules with the pilot lead each month and add regression cases. |
| Policy and balance | Operations protects on-call coverage and accepts slower drafts, but permits no cross-depot disclosure. | A failing isolation test stops rollout even during peak season. |

## Stop 3 — On 2026-12-30 the operations director approved the following diagnosis and policy

**Core challenge.** Dispatchers have to reconcile competing event times while support cannot reliably reconstruct who read each record. Expanding the assistant now would spread both errors to more shifts.

**Guiding policy.** Establish one checked event feed and independently test access and logging before extending the read-only pilot.
