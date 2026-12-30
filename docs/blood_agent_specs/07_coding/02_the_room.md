# The Room

**Every command runs in a closed room. What is not named in it does not exist there.** Therefore nobody has to judge whether a command is dangerous, and nobody has to say yes to each one.

![What a command can read and write, what is not there, and what is done outside](../images/room.svg)

## Why not ask, and why not rules

| Way | What we know |
|---|---|
| a yes for each command | people accept 93% of such questions [14] |
| rules on the text | `echo *` also fits `echo hi > file`; a script can hold anything |
| a list of forbidden commands | `sh -c` got past the one of hero_agent for months |
| a room for files **and** network | one vendor asks 84% less since it has one, and writes that one without the other does not help [31] |

## What is in it

| | |
|---|---|
| **Can be read** | the system, the toolchains that the profile names, the packages of the lock file, `.git` of the workspace |
| **Can be written** | the workspace, an empty home, an empty `/tmp`, a target folder that belongs to this workspace |
| **Is not there** | your home, keys, all of `~/hero/var` with its sockets, other projects, the network, other processes |
| **Variables** | a short fixed list. None of the service |
| **Limits** | processors, memory, disk, seconds per command |

`room_show` gives this for a workspace, made by the same code that makes the room, with the exact command line. So nobody has to believe this page.

**No sockets** is as important as no network: on a Hero, a socket is a way to ask another program to go on the internet, or to act as you.

## How it is made

With `bubblewrap`, a small program that uses the walls the Linux kernel has. blood_agent makes the argument list itself, in the package `room`, which can do nothing else, and starts it. **When the room cannot be made, the command is not run.** There is no way without it.

```bash
blood_agent places          # the folders that are open
blood_agent room 0101       # what a command there can reach, and the exact command line
blood_agent room-try        # forty ways to get out, tried now, on this machine
```

- **Our own file tools run in a room too.** So a link that leads out leads nowhere, for them as for a command. There is no check that somebody could be quicker than.
- **A write outside fails.** The empty folders above the workspace are read-only. Before, such a write seemed to work and was gone afterwards.
- **A workspace with a socket in it is refused,** and one that holds keys or belongs to a service.
- **After each command we look for Git folders** that would start a program outside the room. They are moved out of the workspace, and the model is told.
- **The limits hold for each process**, not for all of them together: memory, open files, size of a file. A group of processes can use more. That needs a cgroup, and is not made.

## What works in it

Tried on 30 December 2026, as an ordinary user:

| Tried | Result |
|---|---|
| start a room | 28 milliseconds |
| the forty ways out | none works. Without walls thirty of them do, so the test can fail |
| `blood check`, `blood test` | good. A test that makes a room itself cannot run in one |
| `cargo check` of hero_acp, 196 packages | good: 53 seconds and 672 MB the first time |
| `cargo check` with a package that this machine never fetched | stops, and names the package |
| `lab build` | **does not work there:** it wants its compiler cache, a lock in `.git` and hero_router |

## Packages

A build needs packages, and a room has no network. The room reads the caches of this Hero: what was built here once is there. **A package that is not there is not fetched yet:** the coder says which one is missing, and a person builds once outside. Fetching by the service itself, only from `room.packages` and only what the lock file names, comes with [work alone](09_the_coder.md).

A new package is code of others, so that stays a question to a person.

## A container instead?

| | bubblewrap | container |
|---|---|---|
| Start | milliseconds | a second or more |
| Uses the toolchains of the Hero | yes | an image must have them |
| Needs | the kernel | an engine; on this machine it refuses our user |
| Root inside, own services, a database | no | yes |

**We begin with bubblewrap.** blood_buildmaster shows the other way for its trials: a container without any folder of the machine, with limits on memory, processors and life, and files sent in. That is right when something must be installed or run as a service. For that, hero_system_sal needs a small domain that makes the container itself, as its domain `guest` does. The general `container` domain can mount any folder and give all privileges, so it can never be a right.

## What a room does not do

- **It does not make the code good.** What the coder wrote runs without a room as soon as somebody merges it. See [Security](../09_security.md).
- **It shares the kernel.** A hole in the kernel is a way out. For code we do not trust at all, a virtual machine is the right wall.
- **It does not stop somebody who reads the result.** What leaves by the change is a question for the gate and for the reader.
