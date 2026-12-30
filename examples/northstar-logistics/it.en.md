> **Northstar Logistics is fictional. All figures, decisions and events are illustrative.**

# Northstar Logistics IT strategy for 2027

CIO. Plan agreed 8 January 2027. Next review on 31 March.

## 1. Purpose and desired future

Dispatchers need one reliable view of late freight. By June they should be able to explain a delay without calling the depot to choose between two times. IT owns the feed and access controls. Dispatch retains the final word on each message.

## 2. How the work runs today

In the latest 100 delays at the two pilot depots, 18 records showed conflicting times. The dispatch screen mixed scan time with receipt time. A weekly replay against carrier records exposed the mismatch. The CIO can move 12 engineer-weeks between development and platform work after protecting on-call cover.

## 3. Agreements with others

- **Above.** The [company](company.en.md) gives IT 12 engineer-weeks in Q1. IT promises a two-depot trial by 31 March to support the company's 20-minute goal.
- **Beside.** Dispatch supplies 20 cases and checks the wording. IT returns a checked view and a manual fallback.
- **Inside.** [Development](development.en.md) gets eight weeks for event ordering and replay. The platform team gets four for access checks. Each team chooses its own implementation.

## 4. Changes around us

Two carriers now send some scans in batches. Arrival order can differ from event order. Platform staff compare the carriers’ weekly schedules with received batches and tell development when the pattern changes.

## 5. Main challenge and approach

A later upload can replace a newer event on screen. Order by scan time, retain both timestamps and ask dispatch to resolve ambiguous cases. A depot must never see another depot’s records.

## 6. Options, choice and refusals

A six-depot display change fits the March deadline only if we drop the replay and access checks. A two-depot trial keeps both checks within 12 engineer-weeks. The CEO and CIO chose the trial. The remaining four depots wait for the June review. We also deferred automated replies.

## 7. Actions and responsibilities

1. By 15 January, dispatch and IT will agree on 20 daytime replay cases.
2. By 15 March, development will pass all 20 cases within eight engineer-weeks.
3. By 31 March, platform engineers will use four weeks to test depot isolation. The CIO will open the trial only if both checks pass.

## 8. Evidence of progress

The CIO agreed to reduce conflicting times from 18 to at most 4 per 100 delays by 30 June. Each week the data lead checks the latest 100 delays at both pilot depots combined against the carrier records. Any cross-depot disclosure stops the trial.

## 9. Open decisions and review

Night coverage is an assumption. Procurement will confirm the two carriers’ night schedules by 15 February. Daytime replay can proceed. At the 31 March review the CIO checks replay and isolation. On 30 June, compare errors with the company's customer wait time before recommending expansion.
