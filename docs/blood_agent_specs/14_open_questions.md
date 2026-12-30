# Open Questions

## Decided

| Question | Decision | By |
|---|---|---|
| Is blood_agent for all work, or for employees only? | **For all agentic work, coding included.** One tool that replaces hero_agent and hero_agent_coder. We had proposed the opposite | you, December 2026 |
| May a proven change leave without a yes? | **Yes, as a pull request in the same repository.** At night too. See below | you, December 2026 |
| May a coder make its own copies of repositories? | **Yes, when it works alone.** Made and removed by the tool, never in `~/hero/code`. Beside you it works in your checkout | you, December 2026 |
| May this repo be public? | **Yes.** Everybody who can sign in to our Forge can read it | you, December 2026 |

## Six questions for you

Each with what we propose. Until you answer, the book follows the proposal.

| # | Question | We propose | What changes with another answer |
|---|---|---|---|
| 1 | **Which parts of hero_agent and hero_agent_coder do people really use?** Neither runs on this machine, so we only counted who calls them from code | let us count, without content, on one Hero that people work with, before phase 1 ends. Most of all: what in the terminal | parts of the table [What We Port](03_what_we_port.md), and how large the terminal becomes |
| 2 | **Who is the employee for other services: the person, or itself?** Today a service sees only the person | begin with the person, and our own log. Ask hero_router for a session with person **and** actor. For the Forge: an account of its own, so that a pull request shows who made it | own keys per employee, and somebody who keeps them |
| 3 | **What may shadowing see?** | only mail, only with the consent of the person who is followed, and no list for the manager. For people in service, ask for legal advice before the first use | hero_router would have to pass on what people do |
| 4 | **How does somebody hear that there is a question?** hero_communicator has notifications and does not run here; blood_communicator has none | the screen "For you" first, and ask for notifications in blood_communicator | mail to outside, or another channel |
| 5 | **Which personas first?** | the coder beside you in phase 3, Market Researcher in 4, the coder alone in 5, Mail Assistant in 7. Then two of the 18 of today, chosen after question 1 | another example in the plan |
| 6 | **May you choose the model, or how hard it thinks, in a conversation?** In both old agents you can. Here the persona names what it needs, and the Hero chooses the model | yes, in a conversation only: one of the roles that the persona allows, for the next answer. Never for work that runs alone, because its score is for one model | without it: `/model` in the terminal does not exist, and somebody who wants more changes the persona |

## A pull request without a yes

At night the coder solves an issue. The issue is text from outside, so everything after it is. The fix is proven. You sleep, and in the morning there is a pull request that the farm has built already.

**What goes without a yes is one method, `change_publish`, and it can do only this:**

- push a branch that is named `agent/…`, never by force;
- open a pull request in the **same** repository from which the code came.

**All else still asks after outside text:** mail, messages, comments, pages. There the reader can be a stranger. In a study, attackers that adapt got around twelve defences, most in over 90% of the tries [10].

**It still asks** when the change is not proven, when it touches a guarded path, or when the skill is not yet at `act_report`. A change that looks like it holds a key cannot be published at all. And merging is for people.

What can still go wrong is that the text of the pull request holds something from another repository, and that the farm runs code on which a stranger had influence. So we build and test three things before we switch it on, in phase 5:

1. the room of that coder holds only repositories that the readers of the target may read too;
2. code in a build on the farm cannot reach the token with which that builder reads our repositories;
3. the made-up attacks of the plan go through with it switched on.

**State: switched off.** The rule is made and tested, and a constant in `server/change_live.blood` keeps it off. For the second condition somebody has to look at the farm itself.

In the profile it is `after_outside = "go"` on that one right, accepted by name by who loads the persona.

## Choices we made without asking

- The new form of the persona is `persona.otoml`, and does not read the old `persona.toml` or agent files.
- One domain per question, twelve in all, in one program.
- **No mode that allows everything,** also not for who asks for it.
- Bubblewrap and not a container. On a Hero where it cannot run, there are no commands.
- No merge by an agent, at any stage.
- The budget of the coder, $20 a day and $200 a month, is a guess.
- First a plain terminal and ACP; the large interface only when people miss it.
- The numbers for stages, deadlines and how long things are kept are ours. Nobody has tested values for them.
- No conversation without a task, so that there is one log.
- Conditions are in CEL, because flows use it as well.
