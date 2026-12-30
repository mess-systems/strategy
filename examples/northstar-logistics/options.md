> **Invented example company; all figures and scenarios are synthetic and illustrative only.**

# Northstar Logistics · Choices for 2027

Both options protect on-call coverage and fit the [12-week change budget](company-brief.yaml).

| Package | Cost and expected effect | Dependencies and risk | Trade-off |
|---|---|---|---|
| A. Repair the feed, restrict support access, replay lookups, then retest AI | [Assumption] 4 + 3 + 3 + 2 engineer-weeks. Check actual effort after the first depot. Faster handling is possible if review time falls. | Access tests and replay must pass before AI sees checked events. Delay in either can consume the pilot window. | Defer the dispatch interface rebuild and any unattended replies. |
| B. Focus on manual dispatch | [Assumption] 5 weeks for reconciliation, 3 for access and 2 for audit. Recheck after the first sprint. Two weeks remain for peak support. | Requires night-shift reviewers. Manual checks can queue at peak. | Freeze AI at the current sample and give up a live measure of time saved. |

## Pilot economics

[Assumption] Using the [AI value model inputs](https://github.com/mess-systems/ai-value-model/blob/a45be23f5188415df34c27809c1dc27b1ef743ba/data/inputs.yaml) as a guide, 600 cases per month × 3 minutes saved × 50% reusable time yields 15 hours per month. At 30 currency units per hour, less 300 in monthly running costs, that leaves 150 per month before setup. At half the volume the balance is −75. Check volume, review time and reuse on night shifts before expanding.

The three non-AI estimates still lack financial models (GAP-001, GAP-002 and GAP-004). The Wazuh design needs a replay drill (GAP-003).

## Stop 4 — On 2026-12-30 the operations director chose A

Fund P1–P4 in that order, with P1 and P2 designed together. Preserve the pilot window only if isolation and replay pass. No interface rewrite, automated replies or broader AI rollout this year.
