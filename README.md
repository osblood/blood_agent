# Blood Agent

Virtual employees for a Hero, in the language [Blood](https://github.com/anomalyco/blood): who they are, what they may do, and what they did.

**This repo is a specification. There is no program yet.** It takes the proven parts of `hero_agent`, makes the persona the centre, and works with `hero_reflex` for all work that comes back.

Read the book: [docs/blood_agent_specs](docs/blood_agent_specs/01_summary.md), and first its [open questions](docs/blood_agent_specs/11_open_questions.md).

| Folder | What is in it |
|---|---|
| `docs/blood_agent_specs` | the book: research, design, plan |
| `services/blood_agent/oschemas` | the contract: 10 domains, with `intent.otoml` |
| `services/blood_agent/flows` | the flow that starts a duty, and three worked examples |
| `examples/personas` | three complete personas |
| `scripts` | the checks below |

```bash
../blood_oschema/target/bin/oschema ids services/blood_agent/oschemas blood_agent   # are the schemas good
scripts/check_flows.py       # the flows, by the hero_reflex that runs here. Nothing is stored or started
scripts/check_personas.py    # the personas: fields, files, and rights against their flows
hdocs build docs/blood_agent_specs --format html --out target/book
```

Work happens on the branch `development`.
