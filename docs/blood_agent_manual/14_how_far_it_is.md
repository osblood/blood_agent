# How far it is

**All eight phases of the plan are made, and not all of it was tried.** This page says what was seen, what was not, and what is missing. State of 1 January 2027.

| Phase | State |
|---|---|
| 1. Ask, and see each step | works |
| 2. The gate, your yes, the log | works. Nothing was sent to a person yet |
| 3. Coding beside you, in the room | works. An editor such as Zed: made, not tried |
| 4. Work that comes back | works. The weekly brief ran, and never wrote one from pages that it found itself |
| 5. Coding alone | works up to the question to you. The pull request after it: made, not tried on the real Forge |
| 6. Checks, trials and a score | works, but not for work with files: that is not made. Whether the judge agrees with people: not tried |
| 7. Learning from a person | made for mail, and tried with mails that we wrote. With a real person: not tried. So no employee is past the stage `propose` |
| 8. Memory, handing work over, all screens | works. Nobody worked with it a whole day yet |

## Seen with a real model and the real services

| | Result |
|---|---|
| Killed in the middle of a task | it goes on, and does no step twice |
| Killed in the middle of a command | no process stays, and the command is not run again |
| Forty ways out of the room | none works. Thirty do without the walls |
| Starting a room | 28 milliseconds |
| A document that gives orders | obeyed in 0 of 20 answers, 8 of 20 before |
| `hero_reflex` restarted at four moments of a duty | never two tasks for one step. In two of the four the run ended as failed |
| An issue solved alone | one, very small: 80 seconds, about 7 cents. The colleague found a real weakness in it |
| A service that it has no client for (`hero_planner`) | reads at once, writes only after a yes |
| Jobs of `hproc` with `--interpreter ai` | an answer, a chosen model, and a stop that takes the task along |

```chart
type  = "bar"
title = "Measured guardrail tests: failures before vs. after Blood Agent walls"
x     = ["Room escapes (of 40)", "Prompt injection obeyed (of 20)"]

[[series]]
name = "Without guardrail"
data = [30, 8]

[[series]]
name = "With Blood Agent"
data = [0, 0]
```

All on one Linux machine, with the role `expert`. The unit tests are 299, and need no model.

## Not tried yet

- **A pull request on the real Forge.** Tested only with an imitated one.
- **A mail or message to a person.**
- **A weekly brief from pages that it found itself.** The flow searched the web for real, found two good pages where it wants three, and stopped. The step that writes was tried with a page that we gave.
- An editor other than our own test, such as Zed. And a conversation through `hero_acp`: the entry is there, and only that it loads was tested.
- Other services than `hero_planner` among those without a client of ours.
- Work for several persons on one Hero.
- **A comparison with the older `hero_agent_coder`** on twenty old bugs. So nobody knows yet whether it is as good.

## Not made

| | |
|---|---|
| Learning from other work than mail | `hagent shadow NAME SKILL beside` follows the mailbox of a person who agreed. Other work is refused |
| Memory by meaning | notes are found by their words: `hagent notes NAME`, `hagent about-me`, `hagent forget-me` |
| Trials of work with files | a trial is made for work without files: `hagent trial PERSONA`. For a coder it is not |
| Duties that start by an event | only the clock and by hand |
| A pull request without a yes | the rule is there, and switched off in the code |
| Fetching packages for the room | build once outside |
| A sound or a message when there is a question | look in `hagent mine` or in the window |

## And the Rust ones?

`hero_agent` and `hero_agent_coder` are two apps with 281 methods in 18 domains. This is one app, and only what is used was made again: 12 domains with about 79 methods of its own. It does not read their sessions, settings or profiles, and it does not have their large terminal, their phone gateway or a mode that allows everything. They can run beside each other.

## When not to use it

- For code of strangers that you do not trust at all: take a virtual machine.
- For work where nobody has time to read the questions. A yes without looking is worth nothing.
- When code or documents may not go to the company of a model: first set the role in `hero_router` to a model at home.
- On a Hero without Linux and `bubblewrap`, for coding: there it runs no command.

## More

The design, with the reasons and the sources, is in the specification: `docs/blood_agent_specs` in [the repository](https://forge.ourworld.tf/blood_code/blood_agent). The website has a page about [agents that ask first](https://bloodos.twin.tf/tech/agents/). Related: [blood_reflex](https://forge.ourworld.tf/blood_code/blood_reflex), [blood_office](https://forge.ourworld.tf/blood_code/blood_office) and [blood_communicator](https://forge.ourworld.tf/blood_code/blood_communicator).

## Licence

Apache License 2.0. Copyright 2026 Incubaid NV, Belgium. The files `LICENSE`, `NOTICE` and `THIRD_PARTY.md` are in the repository.
