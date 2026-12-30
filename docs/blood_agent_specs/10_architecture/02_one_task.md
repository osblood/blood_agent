# One Task

![One task: prepare, ask, tools through the gate, checks](../images/one_task.svg)

## The call to the model

We use the domain `aimodels` of hero_router, with the types that `oschema` makes from its schema.

1. Choose a `call_id`, and follow it with `ai_chat_follow`. That gives only the text as it comes, for who watches.
2. Beside it, ask with `ai_chat`: the role, the messages, the tools with their JSON schema, and `context_name = "blood_agent/<employee>"`. **The answer comes from this call, always whole.**
3. Pass `chat.delta` on to whoever follows the task. At `chat.failover` the text begins again: another model took over.
4. Write the step: the message, the calls it asks for, the cost.

First we wanted to take the answer from the stream. But hero_router does not repeat what was said before somebody listened, so a stream that breaks would mean asking and paying again. Now it only ends the live text.

**The conversation is made from the steps, each time.** A round reads them and does the one thing that is missing: a result, an answer, or the next call. So going on after a restart is no special case. Only a call that was under way is asked again, and can be paid twice; the steps say so.

| Limit of hero_router | What we do |
|---|---|
| no way to stop a call that runs | we stop waiting for it. **What it costs is then not in our count,** only in that of hero_router |
| the reasoning of a model cannot be sent back with the next message | we test with the roles we use, if tools work well without it. If not, it is a request for hero_router |
| no list of prices with the call | the price comes from its catalogue, once a day |

## Tools

There are two kinds. **Built-in tools** for files and commands are compiled in, and end at the [workspace](../07_coding/04_files_and_commands.md). All others are methods that the employee has a right to. The description and JSON schema of such a method come from the OpenRPC document of the service. The model answers with JSON, and here is **a gap**: the binary protocol wants types that are known when compiling, and this method is only known while running.

| Way | Good | Not good |
|---|---|---|
| hero_router packs JSON into binary, over its own socket | works for each service, needs little | we would talk JSON to hero_router |
| A library that packs JSON by the schema, in blood_lib | binary only, and useful for others: blood_code, the Navigator | must be written, and exactly right |
| Only methods that are compiled in | simple and strict | a new right needs a new program |

**We propose the second one.** The rule is binary only between services, and blood_oschema already knows all shapes. For the first phases, the third is enough: read, search, make a document, send a message.

Beside those, each task has four tools of its own: `ask_person`, `remember`, `read_again` (what was cut from the context) and `hand_to`, when the profile allows it.

## When the context gets full

The order of hero_agent: drop what was read twice, shorten old results, and only then let the small model make a summary. The numbers too: at 80% of what the model takes, or 64,000 tokens. The steps keep everything, so nothing is lost.
