# Start

**Five minutes to a first answer.** You need a Hero with `hero_proc` and `hero_router`, and a model behind the role `expert` in `hero_router`. For documents also `blood_office`; for duties `hero_reflex`. For a coder, Linux with `bubblewrap` (`/usr/bin/bwrap`).

## Install

In a checkout of [the repository](https://forge.ourworld.tf/blood_code/blood_agent):

```bash
make run          # build, put hagent in ~/hero/bin, and restart the service
hagent --status   # does it run? 0 yes, 3 no
```

The first time, `make` also fetches the shared libraries next to this checkout, and the language Blood when it is not there.

## Hire somebody

```bash
hagent load examples/personas     # five profiles
hagent personas                   # which there are
hagent hire librarian Mira        # you are its manager
hagent staff
```

`librarian` and `coder` are ready. `bookkeeper`, `mail_assistant` and `market_researcher` are drafts: examples to read and finish. A draft cannot be hired.

## Ask

```bash
hagent ask Mira "What do my open documents say about the budget?"
```

You see the steps on the side, then the answer. This is a real one, of 30 December 2026, over a document with one sentence. It took three calls to a model:

```text
The fence costs 418 euro.

Source: your open document "test_ Garden plan"
```

`hagent steps 0001` shows afterwards what it did, and which right allowed each call.

## In a window

```bash
hnav --app blood_agent/agent
```

![Four employees with their work and what they cost](images/agent-staff.webp)

Four pages: **For you** has the questions, **Staff** who works here, **Work** the tasks with their answers, and **Log** everything that had an effect. Hiring, stages and duties are in the terminal only.

## Start and stop the service

`hagent --start`, `--stop`, `--restart`, `--logs`, `--health`. It runs under `hero_proc`, with the name `hagent`. After a restart, also after a crash, tasks go on from their last step. Its data is in `~/hero/var/blood_agent`, and only you can read it.
