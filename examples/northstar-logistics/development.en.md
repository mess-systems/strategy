> **Northstar Logistics is fictional. All figures, events and decisions are illustrative.**

# Northstar Logistics software development strategy for 2027

Head of development · Agreed 8 January 2027 · Next review 31 March

## 1. Why we exist and what we will become

We build and operate the software behind dispatch, quotes and invoice checks. By December, stable teams will own eight critical services from design through support and recovery. Each team decides how to build and test. IT decides when a depot can launch. Dispatch and Finance keep final decisions on shipments and payments.

## 2. All the work we do today

In 2026, 14 positions and €2.1m covered on-call support, fixes and security patches. Eight and €1.3m delivered requested features. Two and €0.2m maintained old portal integrations. People moved between projects, so only three of eight services had a tested rollback and access check.

The head of development assigns time. Service leads share a release calendar and Operations can veto a peak-hour change. Security replayed a release marked green and found it restored the wrong depot permissions. Independent tests now matter as much as feature completion.

## 3. What we promise each other

- **Above, agreed.** [IT](it.en.md) allocates 24 positions and €3.6m. D1 feeds I1 for reliable delivery (C1). D2 feeds I2 and D4 supports I4 for profitable renewals (C2). D3 supports I3 for continuity (C3).
- **Peers, agreed.** Data defines event times and receives rejected records. Finance maintains approved rates and gives us corrected invoices. Security supplies independent testers and receives release evidence.
- **Inside, agreed.** Service teams choose tools, rotate support and own defects. Two recovery engineers can certify only two depots per quarter alongside their on-call duties. IT and the CEO moved four launches out of March. Shadow reviewers may practise but cannot approve a launch this year.

## 4. What is changing and what could come next

Two carriers now send events in batches. The data lead checks their formats monthly. Engineering leads review AI-assisted changes quarterly for defects and exposure of sensitive data. A new carrier format triggers replay tests before release. Any exposure suspends the affected tool.

## 5. One main challenge and our approach

Short projects leave nobody responsible for software after handoff. We will fund teams for the full life of each service. A named maintainer, independent access test and rehearsed rollback take precedence over a new feature.

## 6. What we choose and what we refuse

Under the same €1.6m change budget we could retain a feature queue and outsource recovery. We would deliver more local requests but remain dependent on handoffs. We chose service ownership and paired training. Decline new depot-specific versions and automatic AI merges. Stop the old connectors as each replacement passes reconciliation. Combining support rotations moves two positions into improvement work.

## 7. Our priorities for the period

The head of development agreed four December results.

| Priority and result | Owner and resources | Measure and dependency |
| --- | --- | --- |
| D1 · Trustworthy shipment events | Event service lead · 3 people · €450k | Depots passing out-of-order replay from 2/6 to 6/6 in the test log. Needs Data’s event definitions. |
| D2 · Pricing changes without manual patches | Pricing lead · 3 people · €450k | Tariff changes covered by automated checks from 45% to 95% in the release log. Finance supplies test rates. |
| D3 · Teams can release and recover safely | Reliability lead · 2 people · €400k | Critical services passing rollback and access tests from 3/8 to 8/8. Security witnesses the tests. |
| D4 · Reviewers can reject faulty AI output | Engineering practice lead · 2 people · €300k | Engineers passing a blind invoice review and generated-code test from 2 to 8. Finance provides examples and Security approves the test environment. |

## 8. Where people and money go, then the first quarter

Within IT, 12 positions and €1.8m run software, ten and €1.6m fund change, and two and €0.2m retire connectors. Total staffing stays at 24 and cost at €3.6m. Each recovery specialist spends half the year on support and half on D3. A test engineer supplies the other D3 position. These are full-time equivalents. Use AI for draft tests on synthetic data only. Require human review of every change.

**First quarter.** In January the event lead will agree replay cases with Data. In February the pricing lead will test rates and the practice lead will run a blind review. In March the reliability lead will rehearse rollback at two depots. A failed permission check blocks release.

## 9. Open decisions and review

Finance will decide by 15 February whether anonymised invoice samples can join the test set. Synthetic cases suffice meanwhile. Each quarter Security rechecks access and Operations samples defects across all four priorities. If failed releases exceed 5%, shift one position from pricing to quality until two clean releases. In December review team coverage and all eight services with IT.
