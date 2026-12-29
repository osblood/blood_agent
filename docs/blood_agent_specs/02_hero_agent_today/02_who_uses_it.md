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

27 methods are used by nobody, not even by its own screens. Among them are the council, the dreams, the cost estimate of a plan and the signature check of the wire log.

## What we could not measure

**Which features people use.** hero_agent does not run on this machine and its tables here are empty. That has to come from a Hero that people work with. It is the first [open question](../11_open_questions.md), because it can change the table in the next chapter.
