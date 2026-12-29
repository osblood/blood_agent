# How Others Do It

What we read, and what it changes in our design. The sources are in [the list](15_sources.md), with what we could not read ourselves. Numbers about models get old within months: each has its date.

## The loop

| Finding | What we do with it |
|---|---|
| Use the simplest thing that works. When the steps are known, write them in code and let the model fill in parts; an open loop only when they are not known (Anthropic, December 2024) [1] | A duty is a flow with fixed steps. The open loop is for tasks where nobody can say the steps beforehand |
| Several agents together did better on research, but used about 15 times the tokens of a chat (Anthropic, June 2025) [2] | Handing over is possible, and off unless the profile names it. The budget covers the whole tree |
| Agents that work long fail by doing too much at once and by saying too early that they are done. A list outside the context helps (Anthropic, November 2025) [3] | The state is in rows, not in the conversation. `done_when` is part of each task |
| An agent praises its own work. Another one that checks helps (Anthropic, March 2026) [4] | `model.judge` may not be the same as `model.work` |

## Tools

Fewer and larger tools work better than each method of an API as a tool [5]. In a test of the vendor, finding tools by search took 8,700 tokens where all tools at once took 77,000, and the right one was chosen more often [6].

We have a natural limit: an employee sees only the methods it has a right to. A profile with more than about 20 methods does too many jobs. We build no tool search in the first phases.

## Memory

- Plain notes with search are hard to beat. On one well-known test, putting the whole conversation in the context did better than a memory product. Both sides of that discussion sell something [7].
- Models are weak at facts that changed and at saying that they do not know [8]. So a note has a date, a source, and a link to what it replaces.
- Memory can be poisoned by somebody who only talks with the agent [9]. So a note from outside text waits for a person.

## Security

**Nobody has solved prompt injection.** In a study of October 2025, attackers that adapt got around 12 published defences, most of them in more than 90% of the tries [10]. So the protection must be in what a task *can* do, not in recognising bad text.

- Three things together are dangerous: private data, text from outside, and a way to send something out [11]. Meta's rule is to give a session at most two of the three, and a person for the third [12]. Our gate does this.
- Plan first, read later: when the steps are fixed before anything from outside is read, that text cannot add a step [13]. A flow is just that.
- People accept 93% of the questions for permission (Anthropic, March 2026) [14]. A question at each step protects nobody. So we ask little, about whole things, and show the exact mail or document.

## Coding agents

| Finding | What we do with it |
|---|---|
| A wall for files **and** for the network, or neither helps. Git keys stay outside, and a program outside checks the branch. 84% fewer questions (Anthropic, October 2025, own numbers) [31] | [The Room](07_coding/02_the_room.md). The push is a method outside it |
| Network off by default; `.git` and the folders of agents cannot be written; secrets only before the agent starts (OpenAI Codex) [32] | the same, and guarded paths |
| Text in the rule files of a repository made two known coding editors run commands in up to 84% of the tries (paper, September 2025) [33] | files in a repository tell how, and never give a right |
| A sandbox was left by files: a Git folder with another name, whose settings a program outside then ran (Pillar Security, on Cursor) [34] | our own programs outside never run what stands in a workspace: Git by a library, no hooks, no links |
| For fixing an issue, a fixed order of three steps did as well as open agents of that time, for less money (paper, July 2024) [35] | the steps around the coder are a flow; only the fix itself is an open loop |
| 59% of 138 checked hard tasks of a much used coding test had faults, and models remembered the answers (OpenAI, February 2026) [37] | we measure on our own old bugs, not on a public list |

The sandbox of Claude Code had such ways out as well, by what it says in the lists of known holes (CVE-2026-55607 and CVE-2026-25725; we read only the summary of them). **Each of these was not a hole in the wall, but something outside that trusted what lay inside.** That is the lesson for our design.

## Judging

- An agent that is right three times out of four is right three times in a row in 42% of the cases [15]. Work that comes back needs *every time*, not *once*. A trial therefore repeats each case and reports both numbers.
- A model as judge agrees with people in about 80% of the cases, and prefers long answers and its own style [16]. So plain rules come first, the judge gets yes-or-no questions, and it is compared with the manager.
- On a test with real freelance projects, the best agent finished 2.5% in October 2025, and 53% on the list as we read it in December 2026 [17]. This moves fast, and about half still fails. A stage must be able to go up without a new program, and to fall by itself.

## Personas

**"You are an expert in ..." does not make a model right more often.** With 162 roles and 2,410 questions there was no reliable gain [18], and a later study with six models agrees [19]. These are tests with questions, not with work over many steps, but nothing we found says the opposite. A role text does change the tone.

So in our profile the voice is one small part. The value is in the procedure, the sources, the rights and the checks.

| Product | What it has | What we take |
|---|---|---|
| CrewAI | role, goal and backstory, all required [20] | The goal. The backstory is the part that studies say does little |
| Claude Code subagents | a file with tools, model, limits, memory; unknown fields are ignored [21] | One folder in Git. But an unknown field is an error with us: a mistyped limit must not be silently no limit |
| Microsoft Entra Agent ID | each agent has its own identity, and a *sponsor*: a person who answers for it. This is required [22] | `reports_to` is always a person, and `owner` answers for the profile |
| Workday | a register of agents with role, skills, access and cost [23] | `staff_overview`, and cost per employee |
| Agentforce | instructions do not replace rules in the action itself [24] | Conditions are in the rights, not in the prompt |

**How much freedom** is a choice apart from how good the agent is. One proposal names five levels by the role of the person: operator, collaborator, consultant, approver, observer [25]. We have four, and per skill.

**Shadowing** is well known for servers and models: a copy of the real request goes to the new version, and its answer is only compared [26]. For agents we found no tested rule for when to let go. **The numbers in this book for going up a stage are our own policy, not science.**

## Work that lasts

- Temporal has named what a schedule must decide: what to do when the last run is not finished, and what to do with missed times [27]. We use the same questions.
- A call can succeed and the program can stop before it knows. So everything that may run twice needs a key [28].
- When something waits for a person, save the exact action first, and do exactly that after the yes [29].
- In delegation the log must say who acted and for whom. When an agent just *is* its user, nobody can tell them apart afterwards [30].
