# Strategy kit

[Русский](README.ru.md)

**Why does your area need to exist, and what should it become by the end of the year?** Start with the people who depend on you and the decisions you own. Use the same nine sections for a company, function, department, product or team.

| Language | Answer the questions | Edit the slides | Preview |
| --- | --- | --- | --- |
| English | [Markdown](templates/strategy-template.en.md) | [PPTX](templates/strategy-template.en.pptx) | [PDF](templates/strategy-template.en.pdf) |
| Русский | [Markdown](templates/strategy-template.ru.md) | [PPTX](templates/strategy-template.ru.pptx) | [PDF](templates/strategy-template.ru.pdf) |

## Start with the work you own

1. **Copy the document into a private folder.** A text editor is enough. Describe your destination in section 1. In section 2 list everything you run, change and intend to stop. Use a recent case to check your conclusions.
2. **Compare promises.** What do you owe others and what do they owe you? If there is no strategy above you, record your assumption, question and safe commitment in section 3. Continue.
3. **Make the choice.** Consider outside changes, identify one main challenge and compare alternatives. Choose 3–5 outcomes for the whole period. Say what you refuse. Allocate people and money before planning the first quarter. Keep open decisions in section 9.
4. **Present the answers.** Remove prompts and fill the 11 slides using the section references on each. Install [IBM Plex Sans and IBM Plex Mono](https://github.com/IBM/plex) for the original layout.

A small team can give short answers and pick three priorities. Work alone or ask an agent to [interview you](skills/assemble-strategy/SKILL.md). You decide which suggestions to accept. The [method](docs/method.md) and [questions for IT, Data, Cybersecurity and AI](docs/add-ons.md) are optional.

## Three 2027 strategies at the fictional Northstar Logistics

| Area | Choice |
| --- | --- |
| [Company](examples/northstar-logistics/company.en.md) | Invest in reliable deliveries, profitable contracts and recovery at six depots. Postpone the seventh. |
| [IT](examples/northstar-logistics/it.en.md) | Divide 60 positions and €9m between running services, four priorities and retiring old systems. [View the deck](examples/northstar-logistics/it.en.pdf) or [edit a copy](examples/northstar-logistics/it.en.pptx). |
| [Software development](examples/northstar-logistics/development.en.md) | Give stable teams responsibility for eight services. With two qualified recovery engineers, the company agrees to launch at two depots per quarter. |

## Why one template works

In Stafford Beer’s [Viable System Model (VSM)](https://en.wikipedia.org/wiki/Viable_system_model), a team can be a whole in its own right and part of a larger whole. Each has work to do, people to coordinate, resources to manage and changes to anticipate. This [repeating pattern](https://vsmg.lrc.org.uk/screen.php?page=recursion) is why a team can write first and compare commitments with the company later.

## Maintaining the public kit

See [AGENTS.md](AGENTS.md). Only the publication privacy scan is a gate. Method suggestions are for the owner to weigh. For contributors, `make check` runs scanner tests and `make verify` also checks tracked files using Python 3.12+, Git and Poppler (`pdftotext` and `pdfinfo`). Review the content, notes and metadata by hand as well.

Credit mess.systems under [CC BY 4.0](LICENSE) for the guides, templates, examples and skill. Code and tests use [Apache 2.0](LICENSE-CODE).
