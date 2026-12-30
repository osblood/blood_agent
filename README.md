# Blood Agent

The one agent of a Hero, for all work, coding included, in the language [Blood](https://github.com/anomalyco/blood). It keeps virtual employees: who they are, what they may do, and what they did. It is to replace both `hero_agent` and `hero_agent_coder`.

It takes the proven parts of both, makes the persona the centre, and works with `hero_reflex` for all work that comes back.

## What works

**Phases 1 to 5 of [the plan](docs/blood_agent_specs/13_the_plan.md): an employee answers and reads, and what it wants to write or send waits for your yes.** You see exactly what would be sent; when that changes after your yes, it is not sent. A coder works beside you in a folder: it reads, changes and runs commands in a closed room without network or keys, and you can go back to each moment. Work that comes back is a duty: `blood_agent duty brief for Rita weekly_brief '0 7 * * 1' topics=... `, then `duty brief on`. Alone, a coder takes an issue, works in a copy of its own, proves the fix (its test is bad before and good after, on a clean copy), lets a colleague look, and asks you. **No pull request was made on the real Forge yet, and it was not compared with `hero_agent_coder` yet.** A method that is not made yet says so.

```bash
make run                                  # build, install, start under hero_proc
blood_agent load examples/personas        # five profiles; the librarian and the coder are ready, the others are drafts
blood_agent hire librarian Mira           # you are its manager
blood_agent ask Mira "What do my open documents say about the budget?"
blood_agent hire coder Kim && blood_agent stage Kim work_along propose "we begin"
cd ~/hero/code/blood_planner && blood_agent talk     # code together, in this folder
blood_agent changes                       # what was made in copies;  change 0001  what it is and how it was proven;  change 0001 ask
blood_agent steps 0001                    # what it did, and what the gate said of each call
blood_agent stage Mira look_up propose "why"   # how far it may go: observe reads, propose asks. Not past what its persona says
blood_agent mine                          # what waits for your yes. Then: blood_agent yes 0001, or no 0001 "why"
blood_agent log                           # everything with an effect;  log-check: whether nobody changed it
blood_agent stop --all "why"              # everybody stops
```

The same in a window: `hnav --app blood_agent/agent`.

It reads its own files, documents that are open in blood_office, and the web when hero_router has a role `web`. Which model it uses stands in the persona, as a role of hero_router.

## The code

| Folder | What is in it |
|---|---|
| `gate` | may this call be made? A package that can do nothing else, and the only one that can say yes |
| `server` | the program. `turn.blood` is one task, `tools.blood` what a model may ask for |
| `room` | the walls around a command: it only makes the command line |
| `models`, `keys`, `office`, `messenger`, `reflex` | clients of hero_router, blood_office, blood_communicator and hero_reflex, made by `make clients` |
| `services/blood_agent` | the contract of 12 domains and six flows, inside the program |
| `examples/personas` | five personas |
| `docs/blood_agent_specs` | the book: research, design, plan. First read its [open questions](docs/blood_agent_specs/14_open_questions.md) |

```bash
make check                   # unit tests, linter, and whether what is generated is right
make test-integration        # the running service with a real model: a kill, a stop, a document with orders in it. A few cents
scripts/check_flows.py       # the flows, by the hero_reflex that runs here
scripts/check_personas.py    # the personas against the flows
```

Work happens on the branch `development`.
