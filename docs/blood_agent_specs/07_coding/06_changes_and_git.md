# Changes and Git

**What comes out of coding is a `Change`: one commit on its own branch, with its proof.** It is what a person reads, what a yes is about, and what is published.

## From work to a pull request

| Step | Method | Who does it |
|---|---|---|
| make | `change_make` | our own script in a room. Commits what is in the workspace |
| prove | `change_prove` | each command in a new room: once on a clean copy of the commit before, once on this one |
| look | `change_files`, `change_diff` | everybody who may see the task |
| ask, or not | a proposal of the kind `change` | shows guarded paths first, then the proof, the review, the diff. Nobody is asked when the change is proven, touches no guarded path, and the skill is at `act_report` |
| publish | `change_publish` | pushes the branch and opens a pull request in the same repository. Its text names the issue |
| ask by hand | `change_ask` | the same question without a flow. After the yes blood_agent publishes it itself |
| or drop | `change_drop` | the branch goes, the row stays |

**The coder has no Git of its own.** In the room it can read the history, and not write it. Commits are made by blood_agent, with the program `git` **in a room of its own**, without hooks and without the settings of the machine. A filter that a repository brings along would run there too, and can reach nothing.

## The proof

"It works now" is what a model says. `Proof` is what happened: the command, the commit, the exit code before and after, the end of the output.

- For a fix, the own test must be **bad before and good after**. Good before means that it proves nothing. A new test does not exist on the old commit, and would be "bad" there for the wrong reason: so its files are put on the old code first.
- The whole test must be good after.
- It runs on a clean copy. So what the coder left behind in its folder, or forgot to add, shows.
- A command that is not there (126, 127) or takes too long did not run. That is no answer, so it proves nothing.
- blood_agent writes it, the model cannot.

What it does not show: that the fix is right for a case that nobody tested, or that a test was not made weaker. For that there is a review, and you.

## What is refused

| Case | What happens |
|---|---|
| a file looks like a key | the change is made, and cannot be published |
| the branch moved since the yes | the yes is for one commit; ask again |
| a push that needs force, or to a branch that is not `agent/…` | there is no way to say it |
| nothing changed | no change; the task must say why |
| more often than `per_day` of the right | refused, also after a yes |
| conflicts with the base | not looked at yet: the Forge shows it |

**Merging is for people.** There is no method for it, and none is planned.

## The keys

A push needs a key of the Forge. It is read from hero_router for that one call, by the part that pushes, and is never in the workspace, in the room, or in what the model sees. That part is `server/forge.blood`. It uses Git only in our own mirror, with only https to our Forge, and passes the key in the variables of that one program: not on its command line, not in a file.

## Beside a person

In your own checkout nothing is committed unless you ask. The changes are in your folder and you do with them what you like. Ask "make a commit of this", and `make_change` does it on your branch, with only the files of this task. Files that you changed yourself are named and left out.

## Going back

Before the first change of each step, the files that it changes are kept, outside the workspace. `undo_list` shows the moments, `undo_to` goes back to one. A command can change files too, so before a command we take a picture of all files that Git does not ignore. HEAD and the index are never touched.

Going back is for files. What left cannot be undone, and `undo_to` says so when something left after that moment.
