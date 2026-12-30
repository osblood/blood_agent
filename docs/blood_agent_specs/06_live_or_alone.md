# Live or Alone

**You can sit beside an employee, or leave it a job. It is the same employee, the same task and the same rights.** A coder in your terminal and a coder that solves an issue at night are not two programs.

![Two ways in and two ways to answer, with everything between them the same](images/live_or_alone.svg)

## What differs

| | Live: a person is there | Alone |
|---|---|---|
| Who starts it | a person, by typing | a duty, a flow, an issue, a person who then leaves |
| Where it works | the folder of the person, `place = "beside"` | its own copy, `place = "copy"` |
| Who answers a question | the person, in the same window | the manager, in the list "For you" |
| While it waits | the window stays open | the task lets go; it costs nothing |
| Steering | say something while it works, or stop it | stop it |
| Hours | any time | only its hours |
| Budget | the same limits. The window shows what it cost so far | the same limits, and `max_usd` for each run |
| Model | the same roles. A person may ask for a better one, within the budget | the role in the profile |
| What is kept | the same steps and the same log; the conversation stays until the person removes it | the same steps and the same log |
| At the end | the changes are in your folder, not committed | a change with its proof, or a reason why not |

In the schema: `Task.live`, `Conversation.workspace_sid`, `Proposal.conversation_sid`.

## How much it asks you: the posture

A person who is there chooses how closely they look. It is one word, and it can change at any moment.

| Posture | Goes on without a question | For |
|---|---|---|
| `look` | reading and searching. No edit, no command | a question about code; a plan first |
| `ask` | the same. Each edit and each command shows and waits | something delicate |
| `work` | everything in the workspace and its room. **The default** | the rest |

**There is no fourth one that allows everything.** What leaves the workspace follows the gate in each posture. A posture can only make it stricter than the rights and the stage say, never wider.

## When you walk away

You close the lid while it works. Nothing changes in what it may do.

- What can go on inside its workspace goes on, within the budget.
- When it needs a yes, the question moves from the window to your list, and the task waits.
- When you come back, `chat_open` with the same folder continues the same conversation.

In hero_agent_coder, being away meant that everything was allowed. That is understandable, because a question that nobody answers stops the work. With a room there is far less to ask, so we do not need it.

## Hiring without ceremony

Nobody wants to fill in a form to ask a question about a folder. So `hagent talk` in a folder hires, the first time, **your own coder**: from the persona `coder`, reporting to you, with the standard budget. Its skill `work_along` starts at `propose`, not at `observe`, because you are there and see what it does. The skill `fix_issue`, where you are not, starts at `observe` like every other.

What it learns beside you helps it when it works alone: the notes are of the employee, not of the session.

## Your folder is also yours

Live, both of you change the same files.

- Before each edit it compares the file with what it has read. Changed by you? It reads again.
- One task at a time may change a workspace. A second one gets its own copy, or waits.
- `undo_to` puts back only what the employee changed. When you changed the same file after it, it says so and leaves that file.
- What you type yourself with `!` is run by your own terminal, as you. It is not in the room, and its output counts as inside.
