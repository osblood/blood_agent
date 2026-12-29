# Versions

**A version is never changed.** Loading a persona makes a row with all its files and their hash. A task names that row, so after a year we can still say with which text it was done.

| Number | Goes up when | For who works with it |
|---|---|---|
| major: 2.0.0 | goals, rights, limits or `stage_max` grew | the manager must accept. All skills fall to `propose` |
| minor: 1.1.0 | a skill or a source was added, a procedure changed | the manager is told. The changed skill falls to `propose` |
| patch: 1.0.1 | words | the manager is told |

The number is checked: `persona_diff` compares the rights and limits, and a version that gives more under a patch number is refused.

**An employee does not move by itself.** `employee_upgrade` does it, by the manager, and back is the same call with the older version. Tasks that run finish on the version they started with.

## From work to a better profile

1. A person corrects something, or says "wrong".
2. It becomes a case.
3. Somebody changes the procedure. The employee may write the proposal, as a note of the kind `how`.
4. A new version is tried on all cases, the old ones too.
5. The manager accepts it.

The files in Git are the truth. A change made in a screen becomes a commit, by a person. An employee has no right on its own folder.
