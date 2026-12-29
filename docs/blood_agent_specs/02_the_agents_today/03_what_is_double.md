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

## And once more in hero_agent_coder

It uses the loop and the tools of hero_agent as a library, and has the rest again.

| What | hero_agent | hero_agent_coder |
|---|---|---|
| Server and schemas | 12 domains, 216 methods | 6 domains, 65 methods, many with the same names |
| Conversations and their table | yes | yes |
| Permission | modes and rules | modes and rules, plus trust per folder |
| Profiles | personas in TOML | agent files in Markdown, and personas |
| Terminal client | yes | yes, a larger one |

**This is why one tool is right.** The engine is shared already; what is double is everything around it. See [hero_agent_coder](05_hero_agent_coder.md).

## Defaults we do not take over

- **Allowed unless forbidden.** The standard mode of the daemon is `Yolo`: a call goes on, apart from deletes, sends and a list of forbidden methods.
- **More freedom when nobody looks.** A goal that asks for the careful mode, and has no person attached, falls back to `Yolo`, because it would stop otherwise (`resolve_detached_mode` in `goals/mod.rs`). The reason is understandable: a question that nobody answers makes the work useless. Our answer is that the work waits, see [Rights and Stages](../05_the_persona/03_rights_and_stages.md).
- **Allowed because the text of a command looks harmless.** A rule like `shell(echo *)` also fits `echo hi > file`. Until July 2026, `sh -c "rm -rf /"` got past the list of forbidden commands, also in the mode that allows all.

## One surprise in the personas

A persona that names a service without its methods gets nothing more than every chat has: the guard on host methods says *naming only a service adds nothing*. The README of hero_personas reads as if it gives every method. The shipped Web Researcher names six services that way. In our format a right always names a method, and a persona whose rights do not cover its own flow is refused when it is loaded.
