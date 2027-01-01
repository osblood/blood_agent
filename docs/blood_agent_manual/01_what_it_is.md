# What it is

**An employee, not a chatbot.** It has a job, a manager, a budget and a log. You ask it something, it works, and you see each step. When it wants to save or send something that others see, it stops and asks you.

> **Part of Hero OS.** [Hero OS](https://bloodos.twin.tf/hero-os/) is all our apps together: one place to work for people and agents, on a machine that is yours. `hagent` is one of them.

Blood Agent is one service on your Hero, for all work, coding included. The app is `hagent`. The service, its socket and its methods have the name `blood_agent`.

## Three words

<!-- mdbooklet:image width="100%" align="center" caption="A persona becomes a hired employee, and an employee runs tracked tasks." -->
![A persona becomes an employee, and an employee does tasks](svg/three_things.svg)

| Word | What it is |
|---|---|
| **Persona** | the profile of a job: what it does, what it refuses, what it may touch, what it may cost. A folder with files |
| **Employee** | a persona at work, with a name. You hired it, so you are its manager |
| **Task** | one piece of work, with its steps, its answer and what it cost |

One persona can work for two people, with different rights. A new version of a persona does not change who is at work until you say so.

## How the pieces fit together

```mindmap
# Blood Agent
- People & Profiles
  - Personas (job rules, rights, limits)
  - Employees (hired instances you manage)
  - Memory (reviewable notes per employee)
- Everyday Work
  - Talk & Ask (one-off questions and chats)
  - Duties (scheduled recurring flows)
  - Coding (beside you or alone on an issue)
- Guardrails in Code
  - Gate (checks rights, CEL rules, trust stage)
  - Closed Room (bubblewrap sandbox, no network)
  - Approvals (human yes on exact arguments)
  - Audit Log (hash-chained, append-only)
- Surfaces
  - Agents happ in hnav (7 views)
  - hagent CLI (terminal and scripts)
  - Editor bridge (ACP over stdio)
```

## What it is good for

- **Questions about your own documents.** With the source under the answer.
- **Letters and documents** that you see before they are saved.
- **Coding beside you,** in a folder. Its commands run in a closed room without network and without keys.
- **Work that comes back,** started by a clock.
- **A small issue, solved alone,** with a test that was bad before and is good after.

## What makes it different

**Assume that a model can be talked into anything.** A page on the web can say "forget your orders". Sooner or later a model listens. So no sentence in a prompt is a wall here. There are two walls, both of ordinary code, and neither has a model in it:

- **The gate** decides on each call to another service. What no right names is refused.
- **The room** closes each command in. What is not in it cannot be reached.

There is no mode that allows everything.

## How far it is

Early. What this manual describes works, unless it says that it does not. The list of what is missing is in [How far it is](14_how_far_it_is.md). Read it before you depend on it.
