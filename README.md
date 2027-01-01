# Blood Agent

**Virtual employees for a Hero, coding included. They ask before anything leaves.** Written in the language [Blood](https://github.com/anomalyco/blood). The program is `hagent`, the service `blood_agent`.

An employee has a job, a manager, a budget and a log. It looks things up in your documents, writes, and codes. What it wants to save or send waits for your yes, and you see exactly what it would be. When that changes after your yes, it is not sent.

![A question of an employee, with the letter that it wrote](docs/blood_agent_manual/img/01_for_you.png)

**[The manual](docs/blood_agent_manual/01_what_it_is.md)**, also as one file to open in a browser: [ebook/blood-agent-ebook.html](ebook/blood-agent-ebook.html). On the web: [the program](https://bloodos.twin.tf/programs/blood_agent/) and [how agents are held](https://bloodos.twin.tf/tech/agents/).

## Why

A model can be talked into anything, by a page, a mail or an issue. So no sentence in a prompt is a wall here. Two walls of ordinary code are: a **gate** that decides on each call to another service, and a closed **room** for each command, without network, keys or your home folder. There is no mode that allows everything.

## Start

You need `hero_proc` and `hero_router`, with a model behind the role `expert`. For documents `blood_office`, for duties `hero_reflex`, for coding Linux with `bubblewrap`.

```bash
make run                                  # build, install, start under hero_proc
hagent load examples/personas             # five profiles; the librarian and the coder are ready, the others are drafts
hagent hire librarian Mira                # you are its manager
hagent ask Mira "What do my open documents say about the budget?"

hagent hire coder Kim && hagent stage Kim work_along propose "we begin"
cd ~/hero/code/blood_planner && hagent talk     # code together, in this folder
```

| Often used | |
|---|---|
| `hagent mine`, `hagent yes 0001`, `hagent no 0001 "why"` | what waits for you, and your answer |
| `hagent steps 0001` | what it did, and what the gate said of each call |
| `hagent staff`, `hagent spent` | who works here, and what it costs |
| `hagent stage NAME SKILL propose "why"` | how far it may go: `observe` reads, `propose` asks. Not past what its persona says |
| `hagent duties`, `hagent changes` | work that comes back; what was made in copies |
| `hagent log`, `hagent log-check` | everything with an effect; whether nobody changed it |
| `hagent stop --all "why"` | everybody stops |

`hagent` alone shows all commands. The same in a window: `hnav --app blood_agent/agent`.

## How far it is

Early. **All eight phases of [the plan](docs/blood_agent_specs/13_the_plan.md) are made, and not all of it was tried.** What works: reading, writing after a yes, coding beside you, duties by the clock, and a coder that solves an issue alone, proves the fix on a clean copy, lets a colleague look, and asks you. Work is checked before it goes out, a new version of an employee is tried on examples first, and it keeps notes that you can read and take away. Learning from a person is made for mail, and not tried with a real person. [Phase by phase](docs/blood_agent_manual/14_how_far_it_is.md).

- **No pull request was made on the real Forge yet,** and nothing was sent to a person.
- It was not compared with `hero_agent_coder` yet. It is to replace that and `hero_agent`; it does not read their data.
- Nobody comes past the stage `propose`. For that it must first work beside a person for 20 cases, and nobody did that yet. A method that is not made says so.
- The web needs a role `web` in `hero_router`. The weekly brief searched it for real, and never wrote one from pages that it found itself.
- Trials for work with files, so for a coder, are not made.

## The code

| Folder | What is in it |
|---|---|
| `gate` | may this call be made? A package that can do nothing else, and the only one that can say yes |
| `server` | the program. `turn.blood` is one task, `tools.blood` what a model may ask for |
| `room` | the walls around a command: it only makes the command line |
| `models`, `keys`, `office`, `messenger`, `reflex` | clients of hero_router, blood_office, blood_communicator and hero_reflex, made by `make clients` |
| `services/blood_agent` | the contract of 12 domains and six flows, inside the program |
| `examples/personas` | five personas |
| `integration_test` | the running service with a real model |
| `docs/blood_agent_manual`, `ebook` | the manual, and what `make manual` makes of it |
| `docs/blood_agent_specs` | the design book: research, design, plan. First read its [open questions](docs/blood_agent_specs/14_open_questions.md) |

```bash
make build                   # target/hagent, for debug
make run                     # release build, into ~/hero/bin, and restart
make check                   # unit tests, linter, and whether what is generated is right
make test-integration        # the running service with a real model: a kill, a stop, a document with orders in it. A few cents
scripts/check_flows.py       # the flows, by the hero_reflex that runs here
scripts/check_personas.py    # the personas against the flows
make manual                  # ebook/blood-agent-ebook.html
```

`make test-integration` puts the data of the service aside and brings it back at the end. Do not run it while somebody works with an employee.

Work happens on the branch `development`.

## Related

[blood_reflex](https://forge.ourworld.tf/blood_code/blood_reflex) runs the flows, [blood_office](https://forge.ourworld.tf/blood_code/blood_office) has the documents, [blood_communicator](https://forge.ourworld.tf/blood_code/blood_communicator) the mail, and [blood_home](https://forge.ourworld.tf/blood_code/blood_home) tells about all of Blood OS.

## Licence

Apache License 2.0: see [LICENSE](LICENSE) and [NOTICE](NOTICE). Copyright 2026 Incubaid NV, Belgium. What the program holds of others is in [THIRD_PARTY.md](THIRD_PARTY.md).
