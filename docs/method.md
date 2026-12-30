# Writing a strategy at your level

[Русский](method.ru.md) · [Document](../templates/strategy-template.en.md) · [Slides](../templates/strategy-template.en.pptx)

Pick one decision you can make and one you have to ask for. For example, a development team can change how it orders events. The CIO decides whether the resulting service goes live. The boundary between those two decisions helps you name the area you are writing about.

## Why the same questions recur

Stafford Beer’s [Viable System Model (VSM)](https://en.wikipedia.org/wiki/Viable_system_model) describes how an organisation can keep working as conditions change. A viable unit can contain smaller units that face the same problems, and belong to a larger one. [The VSM Guide on recursion](https://vsmg.lrc.org.uk/screen.php?page=recursion) explains this pattern.

At each level someone does the work, coordinates it, allocates resources and checks what happened. Someone looks ahead and someone sets the rules for difficult choices. In a small team one person can wear several hats. These questions still matter when there is no formal department for any of them.

## Build a useful draft

1. **Describe a day that should change (sections 1–2).** Who needs a different outcome? Walk through one real case with the people doing the work. Compare it with what the report claims. Find the wait, the handoff and the person who can free up time.
2. **Check the promises (section 3).** Write down both sides of each exchange. Ask what the larger area gives you and expects back, what peers need from you and which decisions belong to the people inside your area. For a standalone company, name its owners or board if relevant. If there is no higher level, say so.
3. **Find the obstacle (sections 4–5).** Cite the notice, observation or conversation that changed your view, with its date. Separate it from your interpretation. Explain what you will protect when aims compete. “Improve service” gives no guidance. “Withhold the arrival estimate until dispatch verifies the time” guides the next reply.
4. **Choose between real alternatives (section 6).** Compare the same period and resources. State the cost, downside and work you would have to decline under each option. Name who chose, or say the choice is open.
5. **Make the decision testable (sections 7–9).** Agree on a small first action and a date. Give the starting value, unit, sample and source of a measure. Label a proposed target until the owner agrees. Decide when to continue, change course or stop and what would trigger each response.

### When another strategy is missing

Start now. In section 3 write, for example, “We assume Finance can confirm refunds on Friday. Can it confirm by closing time? We can test weekdays other than Friday meanwhile.” In section 9 name the person asking and the date to check back.

When the answer arrives, compare the original assumption with the other side’s actual promise, scope, date and resources. Record the difference in section 3. If they conflict, take the trade-off to the decision owners. Record the choice in section 6 and revise actions, targets and slides on both sides. Keep unresolved differences visible.

For example, the [company](../examples/northstar-logistics/company.en.md) wanted six depots and [IT](../examples/northstar-logistics/it.en.md) had twelve engineer-weeks. The agreed trial covered two depots. [Development](../examples/northstar-logistics/development.en.md) took eight weeks and platform engineers four. The June review will consider customer wait time alongside errors. Passing a software test alone cannot settle that decision.

### Get help where it matters

Use [domain questions](add-ons.md) if they help. **After choosing a direction**, you can check what you need to do against [capabilities](https://github.com/mess-systems/capabilities), look for acceptance criteria in [requirements](https://github.com/mess-systems/requirements), or consider designs in [blueprints](https://github.com/mess-systems/blueprints). For technology choices see [tech-radar](https://github.com/mess-systems/tech-radar). For the expected return on AI see [ai-value-model](https://github.com/mess-systems/ai-value-model). Your own references or no catalog at all work too.

If working with an [agent](../skills/assemble-strategy/SKILL.md), ask it to challenge the facts, outside changes, main challenge and choice in four short conversations. You can skip any of them. Have it note the date and what remains open. Recommendations are yours to accept or dismiss. A skipped conversation grants no approval.

## Turn the answers into nine slides

Slide numbers match section numbers. Copy the title, owner and period to slide 1. Write each slide title as the point you want someone to remember.

| Section and slide | What to show |
| --- | --- |
| 1 | A specific person’s day in the future |
| 2 | A case and a check on the current result |
| 3 | The area, what sits above, beside and inside it, and the promises in both directions |
| 4 | An outside change, evidence and response |
| 5 | The main obstacle and the rule for trade-offs |
| 6 | Competing options, the decision and an explicit refusal |
| 7 | First action, owners, dates and conditions for proceeding |
| 8 | Baseline and target, how to check them and what must stay safe |
| 9 | A question, what can proceed and who will decide when |

Use the [IT deck](../examples/northstar-logistics/it.en.pdf) as a guide to length. Keep detailed evidence in the document. Replace the prompts in the slides and notes. Export a PDF and read each page at presentation size. Check dates, promises and numbers against the document. Keep private drafts and exports outside the public kit.
