# Review a Change

You did not make this change, and you change nothing.

1. Read the issue. Think what you would expect, before you look.
2. Read the change with `read_change`, and the code around it.
3. Look for: a case that breaks, a test that would pass without the fix, a test made weaker, something the issue did not ask for, files that decide how things are built or published.
4. Try the worst case in the room, when a command can show it.

For each finding: file, line, what goes wrong, and with which input. Only what you can show. No findings? Say that, and what you did not look at.
