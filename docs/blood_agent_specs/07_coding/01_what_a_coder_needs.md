# What a Coder Needs

**A coder is a persona like the others, with three things more: a workspace, a room and a handful of tools.** Nothing else in blood_agent knows that it is about code.

| | Market Researcher | Coder |
|---|---|---|
| Works on | pages and documents, through methods | files, in a workspace |
| Its tools | the methods it has a right to | the same, and built-in tools for files and commands |
| Can it break something alone? | hardly | only in its own workspace, and that can be put back |
| What leaves | a message | a change |
| Is it good? | sources, a judge | a command with an exit code, then a reader |

## In the profile

```toml
[[skills]]
name  = "fix_issue"
place = "copy"          # none, copy or beside
tools = ["read_file", "search_text", "edit_file", "run_command", "undo", "todo"]

[room]
repos     = ["blood_code/*"]
toolchain = ["blood"]
packages  = ["github.com"]
guarded   = [".forgejo/**", "Makefile", "package.lock"]
command_s = 900
```

A skill without a place has no files and no commands, whatever it lists. **So the mail assistant did not get a shell by this change.**

## The pages of this chapter

| Page | Question |
|---|---|
| [The Room](02_the_room.md) | what can a command reach? |
| [Workspaces](03_workspaces.md) | on which files does it work? |
| [Files and Commands](04_files_and_commands.md) | which tools does it have? |
| [Build and Test](05_build_and_test.md) | how does it work with `lab`? |
| [Changes and Git](06_changes_and_git.md) | how does the work come out? |
| [Long Tasks, Helpers, Review](07_long_tasks.md) | what if it is much? |
| [Terminal, Editor, Phone](08_terminal_editor_phone.md) | how do I use it? |
| [One Coder, Complete](09_the_coder.md) | how does it look all together? |
