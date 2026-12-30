# Summary

**blood_agent is the one agent of a Hero, for all work, coding included. It replaces both hero_agent and hero_agent_coder.** It keeps virtual employees: who they are, what they may do, and what they did. A coder is one of them, a market researcher is another.

**Phases 1 to 5 of [the plan](13_the_plan.md) run since 30 December 2026: an employee answers and reads, writes or sends what a person said yes to, codes beside you in a closed room, has duties that come back by the clock, and solves an issue alone up to the question whether it may be published.** What is not proven yet stands in the plan. The rest of this book is a specification. Of the flows, `duty_start`, `weekly_brief`, `send_document` and `solve_issue` have run; the others only pass the check of hero_reflex.

![Who does what: blood_agent between people, hero_router, hero_reflex and the services](images/who_does_what.svg)

## The main decisions

| Decision | Why |
|---|---|
| **One tool for all agentic work.** One loop, one gate, one memory, one kind of task. Decided by you | hero_agent_coder uses the engine of hero_agent already, and has its own server, sessions, permissions and profiles around it. That half exists twice |
| **A coder is a persona,** with coding skills, a few built-in tools and a place to work | What makes a coder special is where it works, not how it thinks |
| **Live or alone is a way of working, not another program** | The same task, the same rights, the same log. Only who answers a question changes |
| **Commands run in a closed room,** without network, keys, sockets or your home folder. Inside it no question is asked; what leaves it passes the gate | A yes for each command is not looked at after a day, and rules on the text of commands can be talked around |
| **A persona is data that is enforced, not a text that is asked to behave.** Rights, limits, hours and stages are fields; only voice and method are prose | Studies find that a role text changes the tone, not how often a model is right. And a text can be talked around |
| **Persona, employee and task are three things.** The persona is a profile in files, the same everywhere. The employee is that profile at work on one Hero, for one person | Today there is only the first. So nobody can say who is responsible, what it may cost, or how far it is trusted |
| **Trust is per skill, in four stages:** observe, propose, act and report, act | An employee can be good at briefs and new at mail |
| **hero_reflex runs the work that comes back.** blood_agent has no scheduler and no plan engine of its own | hero_agent has its own scheduler beside the one of hero_reflex, and five ways to run a plan or a goal |
| **When it works alone, a yes of a person lies between two flows,** never inside one | hero_reflex cannot wait for a person. Two flows need nothing new, survive a restart and cost nothing while waiting |
| **A change to code comes with proof:** the test was bad before it and is good after it, on a clean copy | Models say too early that they are done. An exit code is a fact |
| **Money is a limit, checked before each call to a model** | hero_router reports the cost, but limits nobody |
| **Only what is used is ported.** 18 domains and 281 methods in two programs become 12 domains and 78 methods, beside the generated ones for stored types | Of the 216 methods of hero_agent we found callers outside the repo for about 35. The coder is called through ACP |

## What is not in it

Phone calls, Telegram, a file browser and editor for people, a model catalogue, a mode that allows everything, and most of the terminal interface of 35,000 lines. [What We Port](03_what_we_port.md) gives the reason for each.

## How to read this book

- **You decide:** this page, [The Persona](05_the_persona/01_overview.md), [Live or Alone](06_live_or_alone.md) and [Open Questions](14_open_questions.md).
- **You want to know if it is safe:** [The Room](07_coding/02_the_room.md) and [Security](09_security.md).
- **You build:** [Coding](07_coding/01_what_a_coder_needs.md), [Architecture](10_architecture/01_parts.md), [The Schemas](11_the_schemas.md) and [The Plan](13_the_plan.md).
- **You work on hero_reflex:** [What Is Missing in Reflex](08_work_that_comes_back/08_missing_in_reflex.md).
