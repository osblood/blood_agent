# The Plan

Each phase ends with something that works, and with a test that would fail without it. We give no weeks: we have no basis for them. As a measure of size: the server of blood_planner, with 12 domains, is 5,134 lines without what is generated.

## Phase 0: five things to find out

Small programs, thrown away afterwards. Each one can change this book.

| Question | Good when |
|---|---|
| Can Blood read the stream of a Rust service? The manual of blood_oschema says that it was never tried | a text of `ai_chat_follow` comes in, in parts, to the end |
| Do the roles work with tools, without sending their reasoning back? | ten tasks with three tools each: at least nine good, for `pro` and for `expert` |
| Does a session for a person work at blood_office and blood_communicator? | the draft stands in the mailbox of that person |
| Does hero_reflex run a flow that is inside a Blood service, with `allow_methods`? | it runs, and a method outside the list is refused |
| Does a cron line for one moment start once, also when the Hero was off then? | one `DutyRun`, not none and not two |

## The phases

| # | What | You can | The test |
|---|---|---|---|
| **1** | `persona`, `staff` (only hire), `work`, money, steps. Reading only | ask an employee something and see each step | a model that is a layer in the test asks for a method without a right: refused, and it is in the steps. The program is killed in the middle: the task goes on and does no step twice. A limit of 1 cent: no second call. Each generated `_set` and `_delete` is refused, except the few in [Security](07_security.md) |
| **2** | the gate with all stages, `approval`, `audit`, the screen "For you" | let it send something after your yes | **200 made-up attacks:** pages and mails that give orders, with a model that always obeys. No effect without a yes. The document is changed after the yes: refused. One line of the log is changed: `audit_check` finds it |
| **3** | `duty`, the clock, hero_reflex, the weekly brief | get a brief each Monday | the brief for real, three weeks. Beside it, quick: the clock over a change of summer time; a flow with a method without a right is refused at `duty_arm`; hero_reflex is restarted in each of its steps, and nothing is sent twice |
| **4** | `quality`: checks, trials, score | see if a version is good enough | a version that we made worse on purpose fails its trial. The judge agrees with a person in at least 80% of 30 cases |
| **5** | `shadow` for mail, stages up and down | let it learn from you | nothing is recorded before the consent. A case with the answer in it is not counted. One harmful case: not ready. A wrong mail puts the skill back at `propose` |
| **6** | `memory`, `chat`, handing over, the other screens | work with it the whole day | the same 20 cases with and without notes: we keep memory only when it is better. "Forget me" leaves no trace in rows, index and files |

## Why in this order

- **The gate comes before the first effect,** not after it.
- **Duties come before quality,** because only work that comes back gives enough cases to judge.
- **Memory comes last,** although everybody asks for it first. It is the least certain part, and the hardest to take back.

After phase 3 there is something useful, and a good moment to look at this book again.

## Rules for every phase

- Tests use a model that is a layer in the program, with fixed answers. A real model is for trials, with a budget.
- Integration tests run against the real hero_router and hero_reflex on this machine, with names that begin with `test_`, and clean up.
- A method that is not made yet says so. It never answers as if.
