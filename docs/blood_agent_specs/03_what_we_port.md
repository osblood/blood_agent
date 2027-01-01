# What We Port

This is about both programs, hero_agent and hero_agent_coder. The three tables of coding say it in short; [Coding](07_coding/01_what_a_coder_needs.md) says how.
**Port** means: the same behaviour, written new in Blood. **Redesign** means: the need is real, the form changes. **Leave out** means: not in blood_agent, now or as planned.

## Port

| What | In blood_agent | Why |
|---|---|---|
| The loop: ask, call tools, repeat, stop | `work`, a plain loop | It is the core, and simple loops do well ([How Others Do It](04_how_others_do_it.md)) |
| Limits on steps, time and money | per skill and per employee | They work, and must cover all work, also in the background |
| Shorter context in three steps, with reading back | the turn | Proven, saves money |
| Noticing loops | the turn | A few lines, prevents the most expensive mistake |
| Live text, stop and steer | `task_follow`, `task_say`, `task_stop` | The part that all outside callers use |
| Calling models by role through hero_router | the client that is made from its schema | No keys in our program |
| Search and read the web | rights on `ai_web_search` and `ai_web_fetch` of hero_router | hero_router has it: no own tool needed |

**For coding:**

| What | In blood_agent | Why |
|---|---|---|
| Edits as a patch, whole files, and refusing a file that changed | `edit_file`, `write_file` | Proven, and a wrong place is the most common mistake |
| Search in text and for names; a map of the repository | `search_text`, `find_symbol`; the map later | Works without an index |
| Commands, also in the background, with output that is cut and can be read back | `run_command`, `read_command`, `stop_command` | Building and testing is half of the work |
| Snapshots and going back | `undo_list`, `undo_to` | Lets a person be generous |
| Checks that compute facts | the check `command`, and `change_prove` | The one kind that was kept there |
| A list of what is to be done | `Task.todo` | Helps long tasks, and people see it |
| One question from a script, with JSON and exit codes | `hagent ask --json` | hero_reflex, `lab` and scripts need it |
| ACP | `hagent acp` | hero_acp, the Navigator and editors work at once |
| Skills in the format `SKILL.md` | read as a procedure | Our 100 skills are written that way |

## Redesign

| What | hero_agent | blood_agent | Why |
|---|---|---|---|
| Persona | `persona.toml` with tools and services | a profile with goals, skills, rights, limits, hours, checks | It must describe a job, not a set of tools |
| Named agents | an id, a persona, a Telegram bot | the employee: a manager, stages, a budget | Somebody must be responsible |
| Permission | 5 modes, 4 layers, most things allowed | one gate, nothing allowed that is not named | One place to read, one place to test |
| Approval | a card in an open chat, 30 minutes | a proposal that is stored, with a deadline of days | Employees work when people sleep |
| Goals, plans, cron | 5 engines, 2 schedulers | a duty: a flow of hero_reflex with a frame around it | hero_reflex checks, runs and shows flows already |
| Memory | 4 stores, runs by itself | one list of notes, each with its source | People must be able to read and correct it |
| Talking | 70 methods | 6 methods; each answer is a task | One kind of work, one log |
| Checks when done | 9 gates, made for code | checks per skill, named in the profile | What "done" means differs per job |
| Delegation | a coordinator with 17 specialists | `hands_to` in the profile; the coordinator is an ordinary persona | No special kind needed |
| Transcript | 3 copies | the steps of a task, and one log of effects | One truth |
| Tools for services | search, describe, call over MCP | the methods of the rights, as tools with their schema | At most some tens, known beforehand |
| Screens | 5 | one happ in hview | It is in the program, and the Navigator shows it |

**For coding:**

| What | hero_agent_coder | blood_agent | Why |
|---|---|---|---|
| What needs a yes | four modes, rules on the text of commands, trust per folder | the same gate, and a room | The text of a command says little about what it does |
| Sessions with a person | an own table and 38 methods | a conversation with a workspace | One kind of work, one log |
| Files that describe an agent | Markdown in four folders | a persona | A file in a repository cannot give rights |
| Hooks of a repository | programs at seven moments, with the rights of the user | commands as a check, in the room | A hook that comes with a repository is code of others |
| A separate place to work | a worktree, in the same `.git` | an own clone | A worktree shares `.git`, and what is written there is run later by others |
| Helpers of the agent | an own kind of agent | a task, handed over | It has the rights, the budget and the log already |
| Sandbox for commands | home readable, network open | nothing that is not named | See [The Room](07_coding/02_the_room.md) |
| When you are away | allows everything | the question goes to the list, the work waits | Freedom must not grow when nobody looks |

## Leave out

| What | Lines or methods | Why, and where it is instead |
|---|---|---|
| Shell outside the room | a mode and a setting | There is no such mode. What a room cannot do becomes a method, or a person does it |
| Most of the terminal interface: vim keys, themes, pictures, own pager | most of 34,800 lines | First a plain terminal, and the windows that speak ACP. More when we have counted that people want it |
| The mode that allows everything, `/afk` | 2 modes | The room gives the speed, without the risk |
| Phone gateway and app | 2,100 and 12,000 lines | Later. The list "For you" on a phone comes first, through hero_router. We keep the idea of the four levels |
| Language servers | 3,800 lines | Later. The compiler in the room says the same, slower |
| Files, preview, terminal, git for people in `workspace` | 36 methods | hero_code, blood_office, blood_foundry |
| Telephone calls | 42,000 lines | A product of its own. It can give an employee a task like everybody else |
| Telegram | 2,300 and 11,000 lines in the server | blood_communicator is our channel |
| Council, advisor, dream, evolve | no callers | Not used. A second opinion is a check with another model |
| Speech, pictures, video | several tools | Methods of hero_router. A right on them is enough |
| Model backends and aliases | 8 methods | hero_router has them |
| Public links to reports | 2,300 lines | blood_publisher |
| Signed wire log | 3,200 lines | Replaced by the chained log of effects, which people can check |
| MCP servers of others | 5,700 lines | Later, when somebody needs one. Then through hero_router |
| Moving old folders and old settings | 2,000 lines | Nothing old is kept working |
| `[runs]` in a persona: what a Hero installs | hero_personas | That is a recipe for a machine, not a person. It should have a file of its own |

## Compared method by method

We went through all 281 methods of the two, 216 of hero_agent and 65 of hero_agent_coder. The tables above name most of them. These were still missing, and this is where they go:

| What | hero_agent or hero_agent_coder | In blood_agent |
|---|---|---|
| Deleting a conversation | `conversation_delete`, a trash with 7 methods | **Port:** `chat_delete`, for good. `chat_archive` is for who may want it back |
| Giving a picture or a file with a question | parts of `message_send` | **Port:** an `Item` in `chat_say`, with `kind` and `location`. For a picture the role `vision` answers |
| `@name` for a file, `/name` for a command | `mention_list`, `slash_command_list` | **Port, in the terminal and the screen:** a file becomes an `Item`, and `/name` starts a skill of that name |
| Making the context shorter when you ask | `connection_compact` | **Port:** it happens by itself, and `/compact` in the terminal does it now |
| Another folder beside the first | `connection_add_dir` | **Redesign:** the `Room` of the workspace names every folder. More folders is a new workspace, because it is more rights |
| Thinking harder, another model | `connection_set_effort`, `connection_set_aiconfig` | **Open:** [question 6](14_open_questions.md) |
| Projects: chats, files and folders that belong together | 16 methods | **Leave out:** a folder is a workspace, and what the agent must know is knowledge of the persona. The files are in hero_code or blood_office |
| Another try from an earlier message | `connection_branch`, `conversation_fork` | **Leave out at first:** `task_again` repeats the last question, and `undo_to` gives the files back |
| Searching in conversations | `connection_search`, `message_search` | `task_search`: each answer is a task |
| What a conversation did | `receipt_get`, `connection_outcomes` | `task_steps` and `audit_search` |
| Conversations of Claude Code | `conversation_import_claude` | **Leave out:** nothing old is read |
| Extensions and hooks of others | 3 methods | **Leave out:** a file in a repository cannot give rights |
| A better prompt, a next question, reporting a mistake in the program | `prompt_improve`, `next_suggest`, `issue_report` | **Leave out:** nobody but its own screens calls them |

## What this means for who uses the two today

**One tool replaces two, but not on one day.** blood_agent has its own name and its own methods, and does not read the old sessions, settings or profiles.

| Who | Changes to |
|---|---|
| flows and services that call hero_agent | `task_start`, `task_wait`, `task_follow` |
| hero_acp, the Navigator, editors | one line: the command `hagent acp`. In hero_acp it is the entry `hagent` |
| jobs of hproc with the interpreter `ai` | `hagent job`, since 1 January 2027 |
| people in a terminal | `hagent talk` in the folder |
| scripts with `-p` | `hagent ask --json` |

The old programs stop when nobody starts them any more, and that is a decision per Hero: see [The Plan](13_the_plan.md).
