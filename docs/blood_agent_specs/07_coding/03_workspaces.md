# Workspaces

**A workspace is one folder on which one task works.** It is a row, `Workspace`: which repository, from which commit, for whom, with which room.

| | `copy` | `checkout` |
|---|---|---|
| For | work alone | work beside a person |
| What it is | an own clone, made by blood_agent | the folder that the person has open |
| Branch | `agent/<employee>/<task>` | the one that is there |
| Where | below `~/hero/var/blood_agent/workspaces` | where it is |
| At the end | removed, when no change waits | stays |

**A checkout must be the top of a Git repository.** Going back needs to know what belongs to it. When its `.git/config` holds a password, it is refused: a command could read it.

Of these two, `checkout` is made. `copy` comes with phase 5.

## An own clone, not a worktree

A worktree is quicker, but it shares `.git` with your checkout. What a command writes there, a hook or a setting, is run later by your own Git, outside the room. So a copy has its own `.git`. Cloning from the checkout on the same disk costs little: Git links the files.

**This does not break our rule against worktrees and second clones.** You decided so: that rule is about people and agents who leave copies behind. This copy is made and removed by the tool, never appears in `~/hero/code`, and nothing but a pull request comes out of it.

It starts from the last commit of the branch at the Forge, not from your folder. What you have not committed is not in it, and it says so when your checkout has open changes.

## Who may have what

- `repo` must fit `room.repos` of the employee.
- The person for whom it works must be able to read that repository.
- One task at a time holds the workspace (`held_by`). When a task waits for a yes, it keeps it.
- After a restart, a workspace of which the folder is gone is `lost`. It is never made again in silence.

## More repositories

Our repositories need each other. The others are in the room **read-only**, when `room.repos` names them. A change in two repositories is two workspaces, two changes and two pull requests, and a person who sees both. That is an escalation in the profile, not something the coder does by itself.
