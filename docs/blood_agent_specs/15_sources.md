# Sources

Read in December 2026. For papers on arXiv we read the summary page, unless it says otherwise.

| # | Source |
|---|---|
| 1 | Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), December 2024 |
| 2 | Anthropic, [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system), June 2025 |
| 3 | Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents), November 2025 |
| 4 | Anthropic, [Harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps), March 2026 |
| 5 | Anthropic, [Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents), September 2025 |
| 6 | Anthropic, [Advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use), November 2025. Numbers of the vendor |
| 7 | Zep, [on the LoCoMo test](https://www.getzep.com/blog/lies-damn-lies-statistics-is-mem0-really-sota-in-agent-memory/), May 2025. Zep sells a memory product |
| 8 | Wu and others, [LongMemEval](https://arxiv.org/abs/2410.10813), October 2024 |
| 9 | Dong and others, [MINJA: memory injection](https://arxiv.org/abs/2503.03704), March 2025 |
| 10 | Nasr and others, [The Attacker Moves Second](https://arxiv.org/abs/2510.09023), October 2025 |
| 11 | Willison, [The lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/), June 2025 |
| 12 | Meta, [Agents Rule of Two](https://ai.meta.com/blog/practical-ai-agent-security/), October 2025 |
| 13 | Beurer-Kellner and others, [Design Patterns for Securing LLM Agents](https://arxiv.org/abs/2506.08837), June 2025. Read in full |
| 14 | Anthropic, [Claude Code auto mode](https://www.anthropic.com/engineering/claude-code-auto-mode), March 2026 |
| 15 | Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), January 2026. The idea is from [tau-bench](https://arxiv.org/abs/2406.12045), June 2024 |
| 16 | Zheng and others, [Judging LLM-as-a-Judge](https://arxiv.org/abs/2306.05685), June 2023 |
| 17 | Mazeika and others, [Remote Labor Index](https://arxiv.org/abs/2510.26787), October 2025, and its [list](https://labs.scale.com/leaderboard/rli), read on 29 December 2026 |
| 18 | Zheng and others, [When "A Helpful Assistant" Is Not Really Helpful](https://arxiv.org/abs/2311.10054), 2023, published 2024 |
| 19 | Basil and others, [Playing Pretend](https://arxiv.org/abs/2512.05858), December 2025 |
| 20 | CrewAI, [Agents](https://docs.crewai.com/en/concepts/agents) |
| 21 | Anthropic, [Subagents in Claude Code](https://code.claude.com/docs/en/sub-agents). The end of the page was not read |
| 22 | Microsoft, [Owners, sponsors and managers of agents](https://learn.microsoft.com/en-us/entra/agent-id/agent-owners-sponsors-managers), December 2026 |
| 23 | Workday, [Agent System of Record](https://newsroom.workday.com/2025-02-11-The-Next-Generation-of-Workforce-Management-is-Here-Workday-Unveils-New-Agent-System-of-Record), February 2025. An announcement |
| 24 | Salesforce, [Agentforce guide](https://www.salesforce.com/agentforce/legacy-guide/) |
| 25 | Feng, McDonald and Zhang, [Levels of Autonomy for AI Agents](https://arxiv.org/html/2506.12469v2), July 2025 |
| 26 | Amazon, [Shadow tests](https://docs.aws.amazon.com/sagemaker/latest/dg/shadow-tests.html) |
| 27 | Temporal, [Schedules](https://docs.temporal.io/schedule) |
| 28 | Temporal, [Activities](https://docs.temporal.io/activity-definition) |
| 29 | LangChain, [Interrupts in LangGraph](https://docs.langchain.com/oss/python/langgraph/interrupts) |
| 30 | IETF, [RFC 8693: Token Exchange](https://www.rfc-editor.org/rfc/rfc8693.html), January 2020 |
| 31 | Anthropic, [Making Claude Code more secure and autonomous](https://www.anthropic.com/engineering/claude-code-sandboxing), October 2025. Numbers of the vendor |
| 32 | OpenAI, [Codex: approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security.md) |
| 33 | [AIShellJack: attacks on coding editors through rule files](https://arxiv.org/abs/2509.22040), September 2025. The 84% is the highest of its results |
| 34 | Pillar Security, [Git directories do not have to be called .git](https://www.pillar.security/blog/git-directories-do-not-have-to-be-called-git). It sells security for agents |
| 35 | Xia and others, [Agentless](https://arxiv.org/abs/2407.01489), July 2024 |
| 36 | [Agent Client Protocol, overview](https://agentclientprotocol.com/protocol/overview) |
| 37 | OpenAI, [Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/), February 2026 |

## In our own code

| What | Where, and which commit |
|---|---|
| hero_agent | `57f28f85d` |
| hero_agent_coder | `80e6630`. The sandbox is in the engine of hero_agent |
| hero_personas | `59c8aba` |
| hero_reflex | `3cd8f75`. The program that runs here is some hours older |
| blood_lib, blood_oschema | `ebd67d8`, `80c7bda` |

What we did run: rooms with bubblewrap on this machine, with blood_planner in them, see [The Room](07_coding/02_the_room.md).

What we counted is from Git and from searching in the code. We did not run hero_agent or hero_agent_coder, and we did not start one flow.
