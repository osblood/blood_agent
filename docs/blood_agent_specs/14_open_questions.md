# Open Questions

## Decided

| Question | Decision | By |
|---|---|---|
| Is blood_agent for all work, or for employees only? | **For all agentic work, coding included.** One tool that replaces hero_agent and hero_agent_coder. We had proposed the opposite | you, December 2026 |

## Eight questions for you

Each with what we propose. Until you answer, the book follows the proposal.

| # | Question | We propose | What changes with another answer |
|---|---|---|---|
| 1 | **Which parts of hero_agent and hero_agent_coder do people really use?** Neither runs on this machine, so we only counted who calls them from code | let us count, without content, on one Hero that people work with, before phase 1 ends. Most of all: what in the terminal | parts of the table [What We Port](03_what_we_port.md), and how large the terminal becomes |
| 2 | **Who is the employee for other services: the person, or itself?** Today a service sees only the person | begin with the person, and our own log. Ask hero_router for a session with person **and** actor. For the Forge: an account of its own, so that a pull request shows who made it | own keys per employee, and somebody who keeps them |
| 3 | **Must something from outside always mean a yes before anything leaves?** See below | first always; later one exception | how much a coder can do at night |
| 4 | **What may shadowing see?** | only mail, only with the consent of the person who is followed, and no list for the manager. For people in service, ask for legal advice before the first use | hero_router would have to pass on what people do |
| 5 | **How does somebody hear that there is a question?** hero_communicator has notifications and does not run here; blood_communicator has none | the screen "For you" first, and ask for notifications in blood_communicator | mail to outside, or another channel |
| 6 | **Which personas first?** | the coder beside you in phase 3, Market Researcher in 4, the coder alone in 5, Mail Assistant in 7. Then two of the 18 of today, chosen after question 1 | another example in the plan |
| 7 | **May a coder make its own clones?** Our rule for people and agents is: work in the one checkout, no second clones | yes, for work alone: made and removed by the tool, never in `~/hero/code`. Beside you it works in your checkout | without it, a coder that works alone would change the folder in which you work |
| 8 | **May this repo be public?** The other repos in blood_code are. This book describes the weak points of three programs | keep it private until they are solved | nothing in the book |

## Question 3, sharper

**The case:** at night the coder solves an issue. The issue is text from outside, so everything after it is. The fix is proven. May it push a branch and open a pull request while you sleep?

| Answer | You get in the morning | What can go wrong |
|---|---|---|
| **A. Always a yes** | a list of proven changes, each waiting for one tap | nothing leaves. You are the bottleneck, and people who tap quickly protect nobody |
| **B. A yes, except to named places where nobody can read more than before.** A branch `agent/…` and a pull request in the **same** repository from which the code came | pull requests, built by the farm already | the text of the pull request could hold something from another repository that the coder could read. And the farm runs code that a stranger had influence on |
| **C. A free skill needs no yes** | everything done, mails and comments too | one well written issue makes it send what it likes, to whom it likes. In a study, attackers that adapt got around twelve defences, most in over 90% of the tries [10] |

**We recommend A until the coder alone works (phase 5), then B, for this one method, when three things are true:**

1. the room of that coder holds only repositories that the readers of the target may read too;
2. code in a build on the farm cannot reach the token with which that builder reads our repositories;
3. the made-up attacks of the plan go through with the exception switched on.

**Never C** for mail, messages, comments or pages. There the reader is a stranger.

The schema can do A and B already: `after_outside = "go"` on the one right `change_publish`, with a condition on the branch, accepted by name by who loads the persona. **So the question is not technical. It is: do you want to look before a proven change is visible to your colleagues, or after?**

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
