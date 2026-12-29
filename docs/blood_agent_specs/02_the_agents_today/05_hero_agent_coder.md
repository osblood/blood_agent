# hero_agent_coder

A coding agent for the terminal, in the manner of Claude Code. Measured at commit `80e6630`: 50,400 lines of Rust and a phone app of 12,000 lines of Dart.

```chart
type = "bar"
title = "Lines of Rust per part, in thousands"
x = ["terminal client", "server", "phone gateway", "bridge to editors"]
[[series]]
name = "thousand lines"
values = [34.8, 13.4, 2.1, 0.2]
```

The bridge to editors is small because its 1,800 lines are shared with hero_agent. The loop, the edits, the search, the checks and the sandbox are not in this repo at all: they are in the engine of hero_agent. We count about 27,000 lines there that exist for coding, without test files.

## What it does

| Part | How |
|---|---|
| Permission | four modes: ask, edits go by themselves (the default in the terminal), plan only, everything. Beside it, rules like `shell(git *)`: allow, ask or deny |
| Trust | rules and hooks that lie in a repository count only after a yes for exactly those files |
| Hooks | own programs at seven moments, for example before each tool. When a hook breaks, the work goes on |
| Going back | a snapshot before each turn, without touching HEAD or the index |
| Helpers | an agent that only explores and a general one, in the background or not |
| Git | a commit text, a commit, a worktree, a pull request |
| Without a person | `-p`: one question, one answer, JSON when asked, seven exit codes |
| Away | `/afk`: allows everything and answers its own questions |
| Phone | a QR code, an encrypted line through a tunnel of Cloudflare, four levels of rights |
| Editors | ACP over standard input and output |

## The sandbox of today

Three things to know, because our design differs in each.

1. **The manual is behind the code.** README and manual say that it is off by default. Since commit `f44029e` the default is `auto`: in a checkout, a command can write only there.
2. **It guards what is written, much less what is read.** By its own text, in a checkout the home folder is readable and the network is shared. Service folders are hidden. So a command can read a key and send it away.
3. **It covers the shell only.** The tools that edit files, the hooks and the MCP servers run outside it.

Its README also says what breaks in it: `lab build`, because that writes in `~/hero/build`, pushing over ssh, and docker. We tried a stricter room on this machine; what works is in [The Room](../07_coding/02_the_room.md).

## Worth keeping

- **Edits as a patch,** found by the text around them, and accepted only when the place is unique. A file that changed since it was read is refused.
- **Checks that compute facts.** The engine once had judges that gave an opinion on whether the work was done. They were taken out, because the opinions did not hold. What stayed: the own test may not fail, what was good may not be bad now, and nobody may say "tests pass" when no command ran.
- **Search without an index,** and a map of the repository that shows the most used files first.
- **Going back** by snapshots that nobody sees in the history.
- **Exactly one result line per question,** and different exit codes, for who calls it from a script.
- **Never commit what looks like a key.**
- **The four levels of the phone:** look, talk, say yes, run things. Settings and trust never leave the machine.
- **57 cases** that play a whole session. The best list there is of what a coder must be able to do.
