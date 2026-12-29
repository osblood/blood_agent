# Build and Test

**Our rule is "build, then test in the real environment". A room is not the real environment.** So there are three places, and each costs more than the one before.

| Where | Finds | Effect | Asks |
|---|---|---|---|
| **1. In the room** | does not compile, tests that need no service | `write_own` | never |
| **2. On the build farm** | does not build from a clean checkout | `send_out`: the code goes to the Forge first | yes, unless the change is published anyway |
| **3. On this Hero** | does not work with the real services | `write_shared`: others use that service too | yes |

## In the room

- **Blood:** `blood check` and `blood test` work, we tried it. Each workspace has its own cache, so the first check takes about 20 seconds and later ones much less.
- **Rust:** by `lab build`, as everywhere. In the room it needs its own target folder, the toolchain, and the packages beforehand. When that works well enough is a proof of phase 0. A first build of a large repository is slow and big; `disk_mb` is there for that.
- `lab` in the room has no settings, no keys and no network. It says so itself, and goes on with what is there. **`lab repo push` and `lab build --push` cannot work there, and must not.**

## On this Hero

Tests that need hero_db or hero_router cannot run in the room. We do not give the room a socket for that: a socket is the way to everything.

Instead the work is made a commit, and a **method with a right** builds that commit, installs one service, runs its tests and puts the old one back. That is `write_shared`, so it asks at `propose`. hero_code has something like it in its domain `repair`: fixed actions, one at a time, each with a receipt. We found nobody who uses it, but the idea is right.

It is not in the first phases. Until then the report of the coder must say which tests could not run. **A proof only speaks about what ran.**

## What a test command is

`Workspace.test` holds the command that must be good at the end. It comes from the duty or from the person, **never from the files or the issue**: who can choose the test can choose `true`.
