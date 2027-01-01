# The coder

**It works beside you in a folder, or alone in a copy of its own.** It is the same employee, with the same log and the same limits.

## Beside you

```bash
hagent hire coder Kim
hagent stage Kim work_along propose "we begin"
cd ~/hero/code/blood_planner
hagent talk
```

The folder must be the top of a Git repository. Type what you want. While it works, what you type goes to it.

| In the conversation | Does |
|---|---|
| `/stop` | stops what it does now |
| `/undo`, `/undo 3` | the moments to go back to, or go back to before the third |
| `/look` | from the next step on it only reads |
| `/ask` | each change and each command waits for you |
| `/work` | it goes on in the folder without questions. The standard |
| `/model`, `/model opus` | which models there are, or another one from the next step on |
| `/quit` | you leave. Its work goes on |

`hagent talk --posture look` begins with looking. `--with NAME` chooses who, `--test "make test"` says how the work is tested, `--model opus` begins with another model.

**Nothing is committed unless you ask.** The changes are in your folder. Ask "make a commit of this" and you get a question with the files.

**Going back** gives the same files, byte for byte. A file that you changed too stays as it is, and is named. What `.gitignore` names is not in the pictures that we take, so that cannot come back.

**Some files always ask:** `.git`, `.vscode`, `.envrc`, `.github` and others that do something by themselves as soon as somebody opens the folder. A persona adds its own, for example `Makefile`.

## Another model

**You can choose another model for one conversation**, with `/model NAME`, in the screen Talk, or in an editor that shows the list. The names are roles of `hero_router`, such as `opus` or `fast`. The name of its own model brings that one back.

- **Then it asks more.** What it may do without a question was shown with its own model. With another one it asks before something leaves, whatever its stage is. The stage itself stays.
- **Only while you are there.** Duties, flows, and work that it does alone keep the model of the persona.
- The limits of money and steps stay the same. A dearer model reaches them sooner.

## In an editor

`hagent acp` speaks ACP, the protocol between editors and coding agents, over standard input and output. It was tested with a small editor of our own, not yet with Zed or the Navigator.

`hero_acp` lists it as **Blood Agent**. Choose the top folder of a Git repository, and hire a coder first: `hagent hire coder Kim --all`.

## Alone

<!-- mdbooklet:image width="100%" align="center" caption="Seven steps of autonomous coding: from reading a Foundry issue in an isolated copy to proving the fix, peer review, and asking a person before opening a pull request." -->
![Seven steps from an issue to the question whether it may be published](svg/coder_alone.svg)

```bash
hagent hire coder Kim --all && hagent stage Kim fix_issue propose "small issues"
hagent hire coder Rob --all && hagent stage Rob review_change propose "looks at Kim"
hagent duty solve for Kim fix_issue hand reviewer=Rob project=0001 issue=0001 \
  repo=blood_code/blood_planner "test=make test"
hagent duty solve on
hagent duty solve now
```

The project and the issue are those of `blood_foundry`. The copy comes from the Forge, so what you did not push is not in it.

**Models say too early that they are done.** So nobody asks the model. The app runs the test itself: on the old code it must be bad, on the new code good, each time on a clean copy in a new room. A test that was good before proves nothing.

## The steps by hand

```bash
hagent copy Kim blood_code/blood_planner     # gives the number of a place
hagent commit 0101 "Fix the sum" "It took one too many"
hagent changes
hagent change 0001                           # its files and its proof
hagent change 0001 diff
hagent change 0001 prove --own "sh test_sum.sh" test_sum.sh "make test"
hagent change 0001 ask                       # may it be published?
hagent change 0001 drop
hagent copy-away 0101
```

After your yes, exactly that commit goes to a branch `agent/...`, never by force, and a pull request is opened. A change that seems to hold a key is not published. **This last step was tested only with a Forge that we imitate. No pull request was made on the real one yet.** Merging is for people: there is no method for it.

In `hnav`, open the **Changes** tab to inspect every change created by coders, check guarded-file alerts and before/after test proofs, read the unified diff file by file, and click **Ask if it may go out** or **Throw away**.
