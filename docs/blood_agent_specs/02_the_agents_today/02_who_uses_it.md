# Who Uses It

**Outside its own repo we find a caller for about 35 of the 216 methods.** We looked for method names in all other checkouts on this machine, in Rust, hflow and hview. Calls that a model makes by itself, or that are built from strings, do not show this way.

| Domain | Methods | With a caller outside | Who |
|---|---|---|---|
| conversation | 70 | 20 | the Navigator, hero_desktop, hero_orchestrator, flows |
| workspace | 36 | 3 | the Navigator |
| system | 21 | 1 | flows |
| memory | 18 | 1, not certain | a screen |
| goal | 15 | 1 | the Navigator |
| tools | 12 | 4 | the Navigator |
| agent | 11 | 1 | demo flows |
| persona | 11 | 2 | hero_provider_hero, hero_orchestrator |
| aibackend | 8 | 2 | flows, hero_orchestrator |
| schedule | 8 | 0 | |
| council | 3 | 0 | |
| skill | 3 | 0 | |

What others really want from it is small: **make a conversation, send a message, wait for the answer, follow it live, answer a question for permission, stop it.** In flows that is nearly the only use: `connection_create`, then `message_send`.

**hero_agent_coder is called in another way.** We found no program that calls its methods. hero_acp starts it as a command and talks ACP with it, the protocol that editors use for agents, and through hero_acp the Navigator does. hero_provider_hero and hero_personas name it too. So whoever speaks ACP can take its place without a change in those programs.

27 methods of hero_agent are used by nobody, not even by its own screens. Among them are the council, the dreams, the cost estimate of a plan and the signature check of the wire log.

## What we could not measure

**Which features people use.** Neither agent runs on this machine, and the tables here are empty. That has to come from a Hero that people work with. It is the first [open question](../14_open_questions.md), because it can change the table in the next chapter.
