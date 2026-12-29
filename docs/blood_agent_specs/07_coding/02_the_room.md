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
| **Can be written** | the workspace, an empty home, an empty `/tmp`, a cache that belongs to this workspace |
| **Is not there** | your home, keys, all of `~/hero/var` with its sockets, other projects, the network, other processes |
| **Variables** | a short fixed list. None of the service |
| **Limits** | processors, memory, disk, seconds per command |

`room_show` gives this for a workspace, made by the same code that makes the room, with the exact command line. So nobody has to believe this page.

**No sockets** is as important as no network: on a Hero, a socket is a way to ask another program to go on the internet, or to act as you.

## How it is made

With `bubblewrap`, a small program that uses the walls the Linux kernel has. The commands are started by hero_system_sal (`cmd.cmd_exec`), which already gives an argument list without a shell, a time limit, live output and stopping a whole group of processes.

blood_agent makes the argument list itself, from the workspace and the profile. **When the room cannot be made, the command is not run.** There is no way without it.

We tried it on this machine, as an ordinary user, with the repository blood_planner:

| Tried | Result |
|---|---|
| start a room | 8 milliseconds |
| look for `~/.ssh`, `~/hero/var`, `/run`, any socket | not there |
| fetch a page | no network |
| write in `.git/hooks` | refused |
| `blood check`, with the package cache read-only | good, 20 seconds the first time |
| `blood test server` | 18 of 18 good |
| `lab build --check` | starts, works without hero_router and without network, then stopped: we had not put `cargo` in the room |
| a link in the workspace to a file outside | **is made, and a program outside follows it** |

The last one is why [the file tools](04_files_and_commands.md) never follow a link out. A real `lab build` in a room is **not shown yet**; it is one of the proofs of phase 0.

## Packages

A build needs packages, and a room has no network. So they come before the work: a fetch by code outside, only from hosts in `room.packages`, only what the lock file names, into a cache that the room can read.

When the coder needs a new package, it changes the list of packages, and the fetch asks a person: a new package is code of others. In a profile that works alone, that ends the task with a question.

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
