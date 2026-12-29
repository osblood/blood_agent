# What Is There Twice

The size comes from the same thing done in several ways, not from the thing being hard. These are the cases that matter for the port.

| What | How many | Which |
|---|---|---|
| Ways to run a plan or a goal | 5 | the goal in a turn, `run_plan`, the goal manager of the server, hero_reflex through `hero_workflow`, and an older checkpoint folder |
| Schedulers | 2 | its own, and the one of hero_reflex |
| Copies of what was said | 3 | an event log, a signed wire log, a table of messages |
| Places for memory | 4 | notes in files, facts about a person, the automatic extraction, an outside provider that is off |
| Ways to search | 6 | text, code, passages, symbols, conversations, tools |
| Ways to call a model | 2 | the one that turns use, and an older one that serves an HTTP path |
| Screens | 5 | three web bundles, the happ, and the same happ again in the Navigator |
| Permission layers | 4 | the mode, the rules, the allow list of the persona, and the guard on host methods |

Also there: a list of plugins for a loader that does not exist, 2,000 lines that move old folders, and a benchmark of hero_db as a tool for the model.

**hero_agent_coder** (50,000 lines) uses the engine as a library and has its own server, sessions, permissions and profiles. So those exist twice as well.

## Two defaults we do not take over

- **Allowed unless forbidden.** The standard mode of the daemon is `Yolo`: a call goes on, apart from deletes, sends and a list of forbidden methods.
- **More freedom when nobody looks.** A goal that asks for the careful mode, and has no person attached, falls back to `Yolo`, because it would stop otherwise (`resolve_detached_mode` in `goals/mod.rs`). The reason is understandable: a question that nobody answers makes the work useless. Our answer is that the work waits, see [Rights and Stages](../05_the_persona/03_rights_and_stages.md).

## One surprise in the personas

A persona that names a service without its methods gets nothing more than every chat has: the guard on host methods says *naming only a service adds nothing*. The README of hero_personas reads as if it gives every method. The shipped Web Researcher names six services that way. In our format a right always names a method, and a persona whose rights do not cover its own flow is refused when it is loaded.
