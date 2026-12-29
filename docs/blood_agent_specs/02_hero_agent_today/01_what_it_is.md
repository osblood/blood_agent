# What It Is

hero_agent is one program that does the work of about ten. Measured at commit `57f28f85d` of 29 December 2026, by counting the files in Git and reading the code.

| | |
|---|---|
| Rust | 629,632 lines in 23 crates |
| Schemas | 12 domains, 216 methods, 3,265 lines |
| Tools for the model | 67 |
| Screens | five in web technology and hview, and a terminal client |
| Origin | an agent in TypeScript of February 2026, rewritten in Rust in April. `NOTICE` names no other project |

## Where the lines are

```chart
type = "bar"
title = "Lines of Rust per part, in thousands"
x = ["engine and libraries", "main screen", "server", "assistant", "telephone", "command line", "commands", "config", "second screen", "all others"]
[[series]]
name = "thousand lines"
values = [252.3, 102.4, 99.4, 46.9, 42.1, 16.9, 12.7, 12.1, 11.6, 33.2]
```

About a third of the engine and libraries are test files. Tests that stand inside a source file are not counted apart, so the product code is smaller than the chart says.

| Part | Lines | Of which test files |
|---|---|---|
| The engine: loop, tools, prompts, goals | 162,800 | 57,300 |
| The other libraries | 89,500 | over 20,000 |
| The server | 99,400 | 11,200 |
| The assistant: personas, Hero integration, turn assembly | 46,900 | 8,000 |

The loop itself, with everything that is around it, is 37,700 lines without its test files. The tools are 35,200.

## How a turn runs

1. Prepare: what is asked, what is remembered, which skills fit.
2. Ask the model through hero_router, with 13 tools always there and the rest found by search.
3. Run the tools it asks for. Shorten old results when the context gets full.
4. When it says it is done, up to nine checks can send it back.
5. Close: write the cost, save, remember.

| Limit | Default |
|---|---|
| Steps in a turn | 50 |
| Cost | $5 a turn, $5 a day |
| Context | 80,000 tokens, shortened at 64,000 |
| Subagents | 3 deep, 4 at the same time |
| A tool | 300 seconds |
| A question to a person | 30 minutes, then refused |

All models are called through hero_router, by role (`pro`, `fast`, `expert`), and no key is in hero_agent. That is right, and we keep it.
