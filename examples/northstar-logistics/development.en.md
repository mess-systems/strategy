> **Northstar Logistics is fictional. All figures, decisions and events are illustrative.**

# Northstar Logistics software development strategy for 2027

Head of development. Plan agreed 8 January 2027. Next review on 31 March.

## 1. Purpose and desired future

We build the screen dispatchers use to explain late shipments. By 15 March, a dispatcher should see the latest scan even if events arrive out of order. We choose the ordering logic. IT decides whether the service goes live.

## 2. How the work runs today

The current build shows the right event in 16 of 20 sample cases. The last message received wins. Developers and testers share one release window. The development lead assigns eight engineer-weeks and checks failing cases against the original event list.

## 3. Agreements with others

- **Above.** [IT](it.en.md) allocates eight engineer-weeks. We owe IT 20 passing replays by 15 March for the two-depot trial on 31 March.
- **Beside.** Dispatch provides the 20 daytime cases through IT by 15 January. We return ambiguous cases for a human decision. Platform engineers supply isolated test accounts and get our build for access tests.
- **Inside.** The service team owns ordering. Test engineers can block a release on any failed case.

## 4. Changes around us

The two carriers' batches can put an old scan last. Each week the platform team shares timing changes. The test lead adds a regression case when a new pattern appears.

## 5. Main challenge and approach

The screen treats the last upload as the latest scan. Use scan time for ordering and keep receipt time for investigation. When the order is unclear, show both and ask for a decision.

## 6. Options, choice and refusals

Sorting only on the screen would take two weeks but leave exports inconsistent. We chose to order events once in the service and test every output. This uses all eight weeks. We will leave the screen redesign and automated replies out of this release.

## 7. Actions and responsibilities

By 15 January, the test lead will agree on the sample with dispatch. We will use five engineer-weeks for the service change and three for replay and rollback tests. On 15 March the development lead will give IT the results and a build that the platform team can test before launch.

## 8. Evidence of progress

The development lead agreed to go from 16 to 20 correct results on the same 20 cases by 15 March. A tester compares the displayed event with the expected decision after every build. A single incorrect depot or ambiguous time shown as certain blocks release.

## 9. Open decisions and review

We lack night examples until Procurement confirms coverage on 15 February. Replay day cases now. Review failures each Friday. If any remain on 15 March, restore the old view, retain manual checks and tell IT the March trial is at risk.
