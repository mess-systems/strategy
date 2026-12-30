# Strategy kit

[Русский](README.ru.md)

**Who depends on your work, and what should they be able to do by the end of the period?** Write one sentence about an ordinary day. That is the start of your strategy.

| Language | Answer the questions | Edit the slides | Preview |
| --- | --- | --- | --- |
| English | [Markdown](templates/strategy-template.en.md) | [PPTX](templates/strategy-template.en.pptx) | [PDF](templates/strategy-template.en.pdf) |
| Русский | [Markdown](templates/strategy-template.ru.md) | [PPTX](templates/strategy-template.ru.pptx) | [PDF](templates/strategy-template.ru.pdf) |

## Start with the work you own

1. **Choose a level.** Name the area you can make decisions about. It could be a company, a function, a department, a product or a team. Write down where your authority ends.
2. **Copy the Markdown file into a private folder.** A text editor is enough. Replace the quoted questions and examples with answers. Start with the sentence above and one recent case. No strategy above you yet? In section 3, write what you assume, what you need to ask and what you can promise now. Keep going.
3. **Make the choice visible.** Compare options and say what you will drop. Put unanswered questions in section 9 with a person to ask and a date. Delete the prompts when you have a draft to share.
4. **Copy the deck.** Each of the nine slides draws on the section with the same number. Replace the questions, diagram labels and footer. Keep proposals visibly open. For the original layout use [IBM Plex Sans and IBM Plex Mono](https://github.com/IBM/plex).

Work alone or ask an agent to [interview you](skills/assemble-strategy/SKILL.md). You own the decisions. The [method](docs/method.md) and [extra questions for IT, Data, Cybersecurity and AI](docs/add-ons.md) are optional.

## One case at three levels

At the fictional Northstar Logistics the CEO wanted all six depots ready by March. IT could test only two in the time available. Compare sections 3 and 6 to see how the promise changed.

| Area | What the owner is trying to change |
| --- | --- |
| [Company](examples/northstar-logistics/company.en.md) | The CEO wants to cut the median wait for a verified update to 20 minutes or less. |
| [IT](examples/northstar-logistics/it.en.md) | The CIO wants conflicting times in at most 4 out of 100 delays. See the [finished slides](examples/northstar-logistics/it.en.pdf) or [edit a copy](examples/northstar-logistics/it.en.pptx). |
| [Software development](examples/northstar-logistics/development.en.md) | The team needs to display the right event in all 20 test cases. |

## Why one template works

In Stafford Beer’s [Viable System Model (VSM)](https://en.wikipedia.org/wiki/Viable_system_model), a team can be a whole in its own right and part of a larger whole. Each has work to do, people to coordinate, resources to manage and changes to anticipate. This [repeating pattern](https://vsmg.lrc.org.uk/screen.php?page=recursion) is why a team can write first and compare commitments with the company later.

## Maintaining the public kit

See [AGENTS.md](AGENTS.md). Only the publication privacy scan is a gate. Method suggestions are for the owner to weigh. For contributors, `make check` runs scanner tests and `make verify` also checks tracked files using Python 3.12+, Git and Poppler (`pdftotext` and `pdfinfo`). Review the content, notes and metadata by hand as well.

Credit mess.systems under [CC BY 4.0](LICENSE) for the guides, templates, examples and skill. Code and tests use [Apache 2.0](LICENSE-CODE).
