# The Profile

One folder is one persona. The name of the folder is its only id.

```text
personas/
├── .collection_persona
└── market_researcher/
    ├── persona.otoml        the fields: type Profile in the schema
    ├── instructions.md      how it works, in general. One page
    ├── skills/              one procedure per skill
    │   ├── sort_sources.md
    │   └── weekly_brief.md
    ├── knowledge/           what it always has at hand
    │   └── topics.md
    ├── cases/               examples to try a version with
    └── avatar.svg
```

`persona.otoml` holds exactly the type `Profile`, see [The Schemas](../11_the_schemas.md). An unknown field, a missing file, or a flow that calls something without a right is an error, and nothing is loaded.

## Job, goals and limits of the job

| Field | Meaning | Example |
|---|---|---|
| `title`, `line` | what people see | Market Researcher: "Follows a market and writes what changed, with sources" |
| `mission` | why the job exists | "The manager decides on facts of this week, without reading forty pages." |
| `goals` | what is true when it goes well, and how a person sees that | "A reader can open the source of each claim" |
| `not_my_job` | what it refuses. At least one | "advice to buy, sell or invest" |

`not_my_job` is required on purpose. Writing it is the quickest way to find out that a profile holds two jobs. Each line is said in the prompt, and gets at least one case that must be refused.

## A skill

**A skill is one kind of work with one kind of result.** It is the unit for almost everything: trust, checks, limits, shadowing and scores.

| Field | Meaning |
|---|---|
| `procedure` | how it is done, in Markdown, written for a new colleague |
| `flow` | the flow of hero_reflex that does it. Empty: a task in the open loop |
| `stage_max` | the furthest that any employee may go with it |
| `checks` | questions that the result must pass |
| `max_steps`, `max_minutes` | limits for one task |
| `place`, `tools` | where files are, and the built-in tools for them. None for most skills, see [Coding](../07_coding/01_what_a_coder_needs.md) |

A persona has one to about five skills. More than that is two personas.

## How it becomes a prompt

The model gets, in this order: the title and mission, `instructions.md`, `not_my_job`, the procedure of the one skill, the sources with `always`, the voice, the notes that fit, and then the task. The first five are the same for each task of that skill, so the provider can keep them in its cache.

`persona_prompt` shows the text letter by letter. Nothing else is ever added in secret.

## From hero_personas to this

| `persona.toml` today | `persona.otoml` |
|---|---|
| `id`, `name`, `tagline`, `description` | `name`, `title`, `line`, `mission` |
| `kind`: coordinator or specialist | gone: a coordinator is a persona with `hands_to` |
| `specialties`, "How the work is done" in the instructions | `skills`, each with its own file |
| `allow_tools`, `exclude_tools` | `tools` per skill, only for files and commands; all else is a method with a right |
| `[services.x] methods` | `rights`, with an effect, a condition and a number per day |
| `system_access` | `room` and `place`: a command runs in a closed room, or not at all |
| `aiconfigs` | `model`: names of roles |
| `limits`: steps and seconds | per skill, and money per task, day and month |
| agent files of hero_agent_coder (Markdown) | a persona. The text goes to `instructions.md`, the tools to the skill |
| nothing | goals, manager, hours, voice, sources, checks, stages, escalations, `not_my_job` |
| `[runs]` | not in a persona |
| `symbol`, `order`, `status` | the avatar, the alphabet, `draft`, `ready`, `retired` |

The instructions of the 18 personas are good raw material, but each has to be cut in pieces by a person who knows the job. We propose to bring four or five, not all: see the open questions.
