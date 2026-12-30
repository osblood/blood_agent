# The Flows

These four files, and the two of [the coder](../07_coding/09_the_coder.md), are in `services/blood_agent/flows`. **All six pass the check of the hero_reflex that runs on this machine.** Every call to hero_router, blood_office and blood_communicator was compared with the services that run here. For the methods of blood_agent itself `scripts/check_flows.py` puts in stand-ins with the exact types of our schema. `duty_start`, `weekly_brief` and `send_document` have run for real; the others have not.

| Flow | Notice |
|---|---|
| `weekly_brief` | Searching and reading is done by the flow, not by a model: what a page says cannot cause another search. The tasks `sort_sources` and `weekly_brief` have **no right with an effect**: they get pages and give text. Each task has a key, the run and the name of the step, so starting it twice gives the same task |
| `send_document` | It starts only after a yes, and has no choice in it |
| `draft_replies` | Nothing leaves. A mail that fails does not stop the others |
| `solve_issue`, `publish_change` | The same two halves: first a proven change, then a pull request. Between them the gate decides if a person is asked |
| `duty_start` | The same for every duty. The clock starts this one |
