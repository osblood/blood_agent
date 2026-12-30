# Files and Commands

Twelve built-in tools and one for reviewers. A skill names the ones it gets; `tool_list` shows them as the model sees them.

| Tool | Does | Notice |
|---|---|---|
| `list_files`, `read_file` | look | at most 2,000 lines at once; says what is missing |
| `search_text` | a pattern in the files | respects `.gitignore` |
| `find_symbol` | where a name is defined and used | by simple rules per language, without a server |
| `edit_file` | a patch | see below |
| `write_file` | a whole file | for new files |
| `run_command` | a command line, in the room | also in the background |
| `read_command`, `stop_command` | output of it, and stopping it | the whole output is kept |
| `undo` | back to an earlier step | |
| `todo` | writes `Task.todo` | the whole list each time |
| `make_change` | makes a commit of the work | only beside a person, and it always asks; alone, the flow does it |
| `read_change` | the change to review | only reads |

These are not methods and need no right: they cannot reach outside the workspace. **The skill gives them, the gate still sees each call**, for the stage, the posture and the guarded paths.

## An edit

The model gives a patch: some lines before, what goes, what comes. blood_agent looks for the place: first exactly, then without looking at spaces, then without looking at the kind of quotes. **Two places that fit are an error,** never a guess. Then:

1. The file has not changed since it was read. Else: read again.
2. The path stays in the workspace, also through links: the edit itself runs in the room.
3. It is not a guarded path. Else: a person.
4. A picture of all files is taken, and the new file is written beside the old one and renamed.

## Going back

Before and after each change we take a picture of the files, in a Git store of our own. Your `.git` is never touched, not even its index.

- `blood_agent undo PLACE` gives the moments, `blood_agent undo PLACE 3` goes back to before the third.
- Files come back byte for byte, with who may read them.
- **Only what the employee changed is put back.** A file that you changed too stays as it is, and is named.
- Going back is a moment too, so it can be taken back.
- What `.gitignore` names is not in the pictures.

## Guarded paths

Some files do nothing in the room and much outside it, by themselves, as soon as somebody opens the folder.

| Always | Because |
|---|---|
| everything named `.git`, and each folder that looks like one inside | Git runs programs that stand in its settings |
| `.envrc`, `.vscode`, `.idea`, `.claude`, `.cursor` and the like | editors, shells and agents run them |
| `.forgejo`, `.github`, `.gitlab-ci.yml` | a server runs them, with its keys |

A profile adds its own, for example `Makefile`. An edit there asks a person, live or alone. A command in the room can still write them, except in `.git`. So they are looked for again when the change is made, and are the first thing that the reader sees.

## Commands

- The line goes to `sh -c` **in the room**. Nobody looks at what it says.
- A command that takes longer than some seconds goes on in the background, and the model can do something else.
- The model gets the head and the tail, at most 64 KiB. The whole is kept and can be read back.
- Output is trusted as much as the workspace is: when it holds text from outside, so does the output.
- At the end of a task all its commands are stopped. When the service stops, also by a kill, no process is left; a command is never run a second time by itself.

## Rules in a repository

`AGENTS.md`, `CLAUDE.md` and skills in a repository are read. They tell **how** the code is written, and are part of the material. They cannot give a right, open the room, choose a model, or start something. That is why there is no question "do you trust this folder?" any more: nothing in the folder is able to do something.
