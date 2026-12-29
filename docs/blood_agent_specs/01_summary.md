# Summary

**blood_agent keeps virtual employees: who they are, what they may do, and what they did.** It is not hero_agent in another language. We take the parts of hero_agent that are proven, make the persona the centre, and leave the rest where it belongs.

This book is a specification. No program exists yet. The schemas in `services/blood_agent/oschemas` and the flows in `services/blood_agent/flows` are part of it: the schemas go through the `oschema` generator and the Blood compiler accepts what comes out; the flows pass the check of hero_reflex. Neither has run.

![Who does what: blood_agent between people, hero_router, hero_reflex and the services](images/who_does_what.svg)

## The main decisions

| Decision | Why |
|---|---|
| **A persona is data that is enforced, not a text that is asked to behave.** Rights, limits, hours and stages are fields; only voice and method are prose | Studies find that a role text changes the tone, not how often a model is right. And a text can be talked around |
| **Persona, employee and task are three things.** The persona is a profile in files, the same everywhere. The employee is that profile at work on one Hero, for one person | hero_agent has only the first. So it cannot say who is responsible, what it may cost, or how far it is trusted |
| **Trust is per skill, in four stages:** observe, propose, act and report, act | An employee can be good at briefs and new at mail |
| **hero_reflex runs the work that comes back.** blood_agent has no scheduler and no plan engine of its own | hero_agent has its own scheduler beside the one of hero_reflex, and five ways to run a plan or a goal |
| **A yes of a person lies between two flows,** never inside one | hero_reflex cannot wait for a person. Two flows need nothing new, survive a restart and cost nothing while waiting |
| **One gate for every call,** in ordinary code, with a log line before and after | hero_agent allows most calls by default, and a goal that nobody watches falls back to its most permissive mode |
| **Money is a limit, checked before each call to a model** | hero_router reports the cost, but limits nobody |
| **Only what is used is ported.** 12 domains and 216 methods become 10 domains and 58 methods, beside the generated ones for stored types | We found callers outside the repo for about 35 of the 216 |

## What is not in it

A coding agent, phone calls, Telegram, a second file browser, a terminal and a model catalogue. [What We Port](03_what_we_port.md) gives the reason for each.

## How to read this book

- **You decide:** this page, [The Persona](05_the_persona/01_overview.md) and [Open Questions](11_open_questions.md).
- **You build:** [Architecture](08_architecture/01_parts.md), [The Schemas](09_the_schemas.md) and [The Plan](10_the_plan.md).
- **You work on hero_reflex:** [What Is Missing in Reflex](06_work_that_comes_back/08_missing_in_reflex.md).
