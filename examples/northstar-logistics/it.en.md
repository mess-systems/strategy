> **Northstar Logistics is fictional. All figures, events and decisions are illustrative.**

# Northstar Logistics IT strategy for 2027

CIO · Agreed 8 January 2027 · Next review 31 March

## 1. Why we exist and what we will become

IT keeps six depots dispatching freight, protects customer records and helps Sales and Finance decide which contracts pay. By December, every depot should use the same shipment history, pricing rules and tested recovery procedure. IT chooses architecture, vendors and staffing. Commercial terms, payment and messages to customers stay with their business owners.

## 2. All the work we do today

In 2026 we used 40 positions and €6m to run networks, devices, identity, business applications, data feeds, security monitoring and support. Sixteen positions and €2.6m funded changes. Four and €0.4m maintained duplicate feeds and portals. The CIO assigns people monthly. A weekly meeting with Operations resolves clashes between releases and dispatch peaks.

Finance compared carrier records with dispatch logs. Only 78% of scans were visible within five minutes. In one case, a late batch replaced a newer event on screen. The same unreliable data feeds route costing and invoice review.

## 3. What we promise each other

- **Above, agreed.** The [company](company.en.md) funds 60 positions and €9m. For C1 we owe a reliable timeline (I1), for C2 costed bids and checked invoices (I2 and I4), and for C3 two-hour recovery (I3).
- **Peers, agreed.** Dispatch supplies shift windows and gets verified events. Finance sets cost rules and signs off payments. IT gives Finance a record of every exception.
- **Inside, agreed.** [Development](development.en.md) has 24 positions and €3.6m within IT. D1 supplies event checks, D2 the pricing service, D3 safe recovery and D4 trained AI reviewers. Teams choose implementation. Only two development engineers can certify recovery. The CEO accepted their limit of two depots per quarter.

## 4. What is changing and what could come next

Carriers have moved to batched uploads and two customers now score lateness. Data staff compare feed delays with contract windows monthly. Security reviews supplier access each quarter. If a carrier changes its invoice format, pause assisted review until Finance has tested it again.

## 5. One main challenge and our approach

Local systems disagree on the events behind delivery times, costs and invoices. Automating them now would spread errors faster. Establish common records, test recovery and keep a person responsible for each commercial decision before scaling automation.

## 6. What we choose and what we refuse

We could spend €3.2m adapting each depot’s portal. Local teams would get features sooner but keep six definitions of a completed delivery. The CIO chose shared services with staged migration. Stop custom portals and retire duplicate feeds. Defer a new customer app. No automatic payment or AI-generated customer promises.

Finance wanted invoice automation first. The same data engineers were needed for dispatch. We reserved the first clean event feed for Operations and limited AI to historical invoices until Data and Security approve live use. The March deadline now covers two depots, with the next pairs in June and September if checks pass.

## 7. Our priorities for the period

The CIO agreed four end-of-year results. Each row includes its share of development.

| Priority and December result | Owner and resources | Measure and dependency |
| --- | --- | --- |
| I1 · One timely shipment record for C1 | Data lead · 6 people · €0.9m | Scans visible within five minutes from 78% to 98% in delivery logs. Needs carrier timestamps and D1. |
| I2 · Reliable costs before quoting for C2 | Applications lead · 5 people · €0.8m | Bids checked against current costs from 40% to 95% in the bid register. Needs Finance rules and D2. |
| I3 · Secure recovery for C3 | Security lead · 6 people · €1m | Depots restoring dispatch within two hours from 1/6 to 6/6 in witnessed drills. Needs D3 and local shift cover. |
| I4 · Less manual invoice work for C2 | AI lead · 3 people · €0.5m | Median handling time including review from 15 to 9 minutes in Finance logs. Requires I1 data, I3 access controls and D4 reviewers. |

## 8. Where people and money go, then the first quarter

The €9m includes payroll and contracts. Run services with 36 positions and €5.4m, invest 20 and €3.2m in the four priorities, and use four and €0.4m to close old services. Consolidating support releases four positions and €0.6m for change. Development accounts for 12, 10 and two of those positions respectively. Cross-train recovery reviewers and teach analysts to check AI exceptions.

**First quarter.** In January the Data lead will reconcile carrier samples. In February Applications will test quotes with Finance and the AI lead will time historical reviews. In March Security will witness recovery at two depots. Go live only if access is isolated and dispatch resumes within two hours.

## 9. Open decisions and review

Procurement will confirm night feeds by 15 February. Until then, use daytime data. Finance and Operations independently sample all four measures each quarter. A wrong payment recommendation pauses AI trials for review. Failed isolation or recovery blocks the next launch. The CIO will move integration capacity to recovery before adding sites. In December compare delivery and margin outcomes with the board.
