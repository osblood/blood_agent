# Terminal, Editor, Phone

All of them are only windows. The work is in the server, and goes on when the window closes.

| Window | How | When |
|---|---|---|
| **a script, a flow** | `hagent ask --json`, or `task_start` | first |
| **the Navigator, an editor** | `hagent acp` | first |
| **a plain terminal** | `hagent talk` in a folder | first |
| the happ "Staff" | hview | with the other screens |
| a full terminal interface | | after counting |
| phone | the list "For you" | later |

## ACP: many windows for one small program

ACP is a protocol between editors and coding agents. The editor starts a program and talks JSON with it over standard input and output [36]. hero_acp speaks it, and gives each agent that does a window in the Navigator. **So one small command gives us the Navigator, Zed and others, without a screen of our own.**

| ACP | blood_agent |
|---|---|
| `session/new`, with a folder | `chat_open` |
| `session/load` | `chat_open` with the same folder |
| `session/prompt`, updates | `chat_say`, `task_follow` |
| `session/request_permission` | a proposal with a `conversation_sid`, then `proposal_decide` |
| `session/set_mode` | `chat_posture`: look, ask, work |
| `session/set_model` | `chat_model`. `session/new` and `session/load` give the list of `chat_models` |
| `session/cancel` | `task_stop` |

`hagent acp` holds nothing. It opens a session at `rpc_bin.sock` as the person who started it, and translates. An editor sends its own MCP servers along; they are not used, and the first message says so. **A window that closes gives no answer:** the question stays in "For you".

## The terminal

```bash
cd ~/hero/code/blood_planner
hagent talk                          # with your coder, in this folder
hagent talk --posture look           # it only looks
hagent ask Kim "why is this test slow?" --in .   # one answer, and out
hagent ask Kim "..." --in . --json   # one line for a script
hagent mine                          # what waits for your yes
```

Without arguments `hagent` shows its help, as each of our programs does.

The terminal is plain: lines that scroll, the text as it comes, one line per tool, a diff in colour, a question with yes, no and why. What you type while it works goes to the work; `/stop`, `/undo`, `/look`, `/ask`, `/work` and `/quit` are for you. That is about a hundred lines, not 35,000. The large interface of today has a lot, and we do not know which parts people use. That is part of open question 1.

`ask` gives **one** result line with `--json`, and these exit codes:

| Code | Means |
|---|---|
| 0 | done, all checks good |
| 1 | failed, or a check was not good |
| 2 | wrong use |
| 3 | a limit: money, steps or time |
| 4 | waits for a yes. The number of the proposal is in the answer |
| 130 | stopped |

**Code 4 is new.** A script that meets a question does not get "refused" and does not get "allowed": it can come back later.

## The phone

The gateway of today is well made: paired by a code, encrypted, and only four levels of rights. But most of what one wants on a phone is to say yes or no, and to see how it goes. That is the list "For you", and hero_router brings that to a phone when it brings the Navigator there. We build no own tunnel.

We keep its rule for all windows that are not on the machine: **settings, rights and stages change only on the Hero itself.**
