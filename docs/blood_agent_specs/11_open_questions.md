# Open Questions

Eight questions for you, each with what we propose. Until you answer, the book follows the proposal.

| # | Question | We propose | What changes with another answer |
|---|---|---|---|
| 1 | **Which parts of hero_agent do people really use?** It does not run on this machine, so we only counted who calls it from code | let us count, without content, on one Hero that people work with, before phase 1 ends | parts of the table [What We Port](03_what_we_port.md) |
| 2 | **Is blood_agent for all work, or for employees only?** | employees only. Coding stays with hero_agent_coder and the other coding agents | a sandbox, files, git: a much larger program |
| 3 | **Who is the employee for other services: the person, or itself?** Today a service sees only the person | begin with the person, and our own log. Ask hero_router for a session with person **and** actor | own keys per employee, and somebody who keeps them |
| 4 | **Must text from outside always mean a yes of a person before something leaves?** | yes, at every stage. It is strict, and it is the only protection we trust | an employee could answer mails alone, and be misled by one |
| 5 | **What may shadowing see?** | only mail, only with the consent of the person who is followed, and no list for the manager. For people in service, ask for legal advice before the first use | hero_router would have to pass on what people do |
| 6 | **How does somebody hear that there is a question?** hero_communicator has notifications and does not run here; blood_communicator has none | the screen "For you" first, and ask for notifications in blood_communicator | mail to outside, or another channel |
| 7 | **Which personas first?** | Market Researcher in phase 3, Mail Assistant in phase 5. Then two of the 18 of today, chosen after question 1 | another example in the plan |
| 8 | **May this repo be public?** The other repos in blood_code are. This book describes the weak points of hero_agent and hero_router | keep it private until they are solved | nothing in the book |

## Choices we made without asking

- The new form of the persona is `persona.otoml`, and does not read the old `persona.toml`.
- One domain per question, ten in all, in one program.
- The numbers for stages, deadlines and how long things are kept are ours. Nobody has tested values for them.
- No conversation without a task, so that there is one log.
- Conditions are in CEL, because flows use it as well.
