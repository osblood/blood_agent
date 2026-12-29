# What We Port

**Port** means: the same behaviour, written new in Blood. **Redesign** means: the need is real, the form changes. **Leave out** means: not in blood_agent, now or as planned.

## Port

| What | In blood_agent | Why |
|---|---|---|
| The loop: ask, call tools, repeat, stop | `work`, a plain loop | It is the core, and simple loops do well ([How Others Do It](04_how_others_do_it.md)) |
| Limits on steps, time and money | per skill and per employee | They work, and must cover all work, also in the background |
| Shorter context in three steps, with reading back | the turn | Proven, saves money |
| Noticing loops | the turn | A few lines, prevents the most expensive mistake |
| Live text, stop and steer | `task_follow`, `task_say`, `task_stop` | The part that all outside callers use |
| Calling models by role through hero_router | the client that is made from its schema | No keys in our program |
| Search and read the web | rights on `ai_web_search` and `ai_web_fetch` of hero_router | hero_router has it: no own tool needed |

## Redesign

| What | hero_agent | blood_agent | Why |
|---|---|---|---|
| Persona | `persona.toml` with tools and services | a profile with goals, skills, rights, limits, hours, checks | It must describe a job, not a set of tools |
| Named agents | an id, a persona, a Telegram bot | the employee: a manager, stages, a budget | Somebody must be responsible |
| Permission | 5 modes, 4 layers, most things allowed | one gate, nothing allowed that is not named | One place to read, one place to test |
| Approval | a card in an open chat, 30 minutes | a proposal that is stored, with a deadline of days | Employees work when people sleep |
| Goals, plans, cron | 5 engines, 2 schedulers | a duty: a flow of hero_reflex with a frame around it | hero_reflex checks, runs and shows flows already |
| Memory | 4 stores, runs by itself | one list of notes, each with its source | People must be able to read and correct it |
| Conversation | 70 methods | 4 methods; each answer is a task | One kind of work, one log |
| Checks when done | 9 gates, made for code | checks per skill, named in the profile | What "done" means differs per job |
| Delegation | a coordinator with 17 specialists | `hands_to` in the profile; the coordinator is an ordinary persona | No special kind needed |
| Transcript | 3 copies | the steps of a task, and one log of effects | One truth |
| Tools for services | search, describe, call over MCP | the methods of the rights, as tools with their schema | At most some tens, known beforehand |
| Screens | 5 | one happ in hview | It is in the program, and the Navigator shows it |

## Leave out

| What | Lines or methods | Why, and where it is instead |
|---|---|---|
| Editing code, code search, LSP, checkpoints, test baseline | much of the engine | hero_agent_coder and other coding agents. An employee can start one through hero_code |
| Shell and scripts | tools | There is no sandbox in Blood, and a shell goes around every right. A method is missing? Add it to a service |
| Files, preview, terminal, git in `workspace` | 36 methods | hero_code, blood_office, blood_foundry |
| Telephone | 42,000 lines | A product of its own. It can give an employee a task like everybody else |
| Telegram | 2,300 and 11,000 lines in the server | blood_communicator is our channel |
| Council, advisor, dream, evolve | no callers | Not used. A second opinion is a check with another model |
| Speech, pictures, video | several tools | Methods of hero_router. A right on them is enough |
| Model backends and aliases | 8 methods | hero_router has them |
| Public links to reports | 2,300 lines | blood_publisher |
| Signed wire log | 3,200 lines | Replaced by the chained log of effects, which people can check |
| MCP servers of others | 5,700 lines | Later, when somebody needs one. Then through hero_router |
| Moving old folders and old settings | 2,000 lines | Nothing old is kept working |
| `[runs]` in a persona: what a Hero installs | hero_personas | That is a recipe for a machine, not a person. It should have a file of its own |

## What this means for who uses hero_agent today

Nothing changes for them. blood_agent has its own name and its own methods, and nobody is moved by this plan. The callers in [Who Uses It](02_hero_agent_today/02_who_uses_it.md) could change to three methods: `task_start`, `task_wait` and `task_follow`.
