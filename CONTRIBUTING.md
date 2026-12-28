# Contributing

Contributions are welcome, and new demos most of all: one attack, implemented twice, as a
vulnerable and a fixed version.

**New to open source?** This page explains every step, from forking the repository to the
merged pull request, and what to do when a check fails. Start with
[your first pull request](#your-first-pull-request): one line with your name, through the
whole process. If you get stuck, open the pull request anyway and ask your question in it.
A draft pull request is a good way to get early feedback.

Everyone taking part follows the [Code of Conduct](CODE_OF_CONDUCT.md). Contributions are
accepted under the [MIT license](LICENSE).

> [!IMPORTANT]
> **The ground rules in one line:** everything binds to `127.0.0.1`, nothing uses real
> credentials or real data, and nothing targets someone else's systems.
> [The details](#ground-rules).

| You want to | Start here |
| --- | --- |
| Learn git and the pull request process on something small | [Your first pull request](#your-first-pull-request): add your name to `CONTRIBUTORS.md` |
| Add a demo | [Before you start](#before-you-start), then [step by step](#add-a-demo-step-by-step) |
| Fix a typo, a sentence or a broken link | [A small fix, straight on GitHub](#a-small-fix-straight-on-github): nothing to install |
| Report a problem, or propose a demo before building it | [Open an issue](https://github.com/nemanjaASE/mithridates/issues/new/choose) |
| Find a small task to start with | [Issues labelled *good first issue*](https://github.com/nemanjaASE/mithridates/labels/good%20first%20issue) |
| Look up a rule, an option or a check | [Reference](#reference) |

**Adding a demo at a glance:**

| | Step | What you do | Done when |
| :-: | --- | --- | --- |
| <img src="docs/assets/icons/users.svg" width="30" height="23" alt=""> | [1](#1-fork-and-clone), [2](#2-create-a-branch) | fork and clone the repository, create a branch | you are on `feat/<topic>-demo` |
| <img src="docs/assets/icons/zap.svg" width="30" height="23" alt=""> | [3](#3-generate-the-demo) | generate the demo | `demos/<topic>-demo/` exists and starts |
| <img src="docs/assets/icons/target.svg" width="30" height="23" alt=""> | [4](#4-write-the-attack-and-the-fix), [5](#5-run-it-and-try-the-attack) | write the attack and the fix, and try them | the attack works on `vulnerable` and fails on the fixed variant |
| <img src="docs/assets/icons/layers.svg" width="30" height="23" alt=""> | [6](#6-draw-the-figures), [7](#7-write-the-documentation) | draw the figures, write the README and the write-up | no `TODO(attack)` marker is left |
| <img src="docs/assets/icons/shield.svg" width="30" height="23" alt=""> | [8](#8-check-it) | run the checks | `python scripts/lab.py check` passes |
| <img src="docs/assets/icons/pull-request.svg" width="30" height="23" alt=""> | [9](#9-commit-and-push)–[11](#11-after-the-merge) | push, open the pull request, clean up | every check on the pull request is green |

<p align="center"><img src="docs/assets/meander.svg" alt="" width="100%"></p>

## <img src="docs/assets/icons/target.svg" width="30" height="23" alt="">Before you start

### What makes a good demo

- **One attack**, with a cause you can point to in a single file.
- **A defense in one place.** If the defense requires rewriting half the service, choose a
  smaller feature to attack.
- **Visible impact.** Show what the attacker gains, not only that something broke. For
  example, after a SQL injection, show that the attacker is now logged in as the admin, not
  only that the query returned data.
- **Runs on a laptop, offline.** No paid services, no accounts to create, no cloud
  credentials. A demo that needs a model runs it locally, on CPU.

Good candidates: web and API flaws, authentication and session handling, access control,
file handling, deserialization, SSRF, network and protocol attacks, container and
supply-chain weaknesses, and attacks on AI applications. If you are not sure, propose the
idea in an issue first.

### Ground rules

This repository contains deliberately vulnerable code for teaching. Keep it that way:

- Demos are for **local, isolated** use. Bind to `127.0.0.1`, never to `0.0.0.0` on the
  host.
- No real credentials, no real customer data, and no payloads that target someone else's
  systems. Use clearly fictional accounts.
- Nothing that is only useful for attacking third parties: no scanners aimed at live hosts,
  no stolen data, and no working exploits for unpatched software in the wild. The subject is
  the vulnerable code in this repository and how to fix it.

### What you need

| Tool | What it is for | Check that it works |
| --- | --- | --- |
| [Git](https://git-scm.com/downloads) | getting the code and sending your changes | `git --version` |
| [Docker Desktop](https://docs.docker.com/get-started/get-docker/), or Docker Engine with Compose v2.20 or newer | running the demos | `docker compose version` |
| [Python](https://www.python.org/downloads/) 3.11 or newer | the repository's scripts | `python --version` |
| [uv](https://docs.astral.sh/uv/getting-started/installation/) | the checks, and each demo's dependencies | `uv --version` |
| [Bruno](https://www.usebruno.com/downloads), optional | sending the attack and the defense requests | |
| A [GitHub account](https://github.com/signup) | your fork and the pull request | |

> [!TIP]
> On Windows, run the commands below in **Git Bash** (installed with Git) or in PowerShell 7.
> On macOS and Linux, `python` may be called `python3`.

<p align="center"><img src="docs/assets/meander.svg" alt="" width="100%"></p>

## <img src="docs/assets/icons/play.svg" width="30" height="23" alt="">Add a demo, step by step

The commands below contain placeholders in angle brackets. Replace each one, including the
brackets, with your own value, and type the rest exactly as written:

| Placeholder | What to put there | For example |
| --- | --- | --- |
| `<you>` | your GitHub username | |
| `<topic>` | your demo's short name, in lowercase; its folder becomes `demos/<topic>-demo` | `xss`, `ssrf`, `idor` |
| `<Attack name>` | the attack's full name | `Cross-site scripting` |
| `<summary>` | what your change does, in a few lowercase words | `reflected XSS on the search page` |

### 1. Fork and clone

Click **Fork** at the top of [the repository's page](https://github.com/nemanjaASE/mithridates).
GitHub creates your own copy, `github.com/<you>/mithridates`, which you can change freely.
Then clone it:

```bash
git clone https://github.com/<you>/mithridates.git
cd mithridates
git remote add upstream https://github.com/nemanjaASE/mithridates.git
```

<details>
<summary>What a fork, a clone and <code>upstream</code> are</summary>

- A **fork** is your copy of the repository on GitHub. You cannot push to the original, so
  you push to your fork and ask for your change to be merged. That request is a *pull
  request*.
- A **clone** is a copy of your fork on your own computer, where you do the work.
- **`upstream`** is the name for the original repository. Your clone already calls your fork
  `origin`; `upstream` lets you fetch what others have merged in the meantime.

</details>

### 2. Create a branch

A branch keeps your change separate from `main`, so your fork's `main` stays a copy of the
original:

```bash
git switch -c feat/<topic>-demo
```

The branch name is only for you; no check reads it.

### 3. Generate the demo

```bash
python scripts/new_demo.py <topic> --title "<Attack name>"
```

<p align="center">
  <img src="docs/assets/terminal/new-demo.png" width="600" alt="python scripts/new_demo.py xss --title &quot;Cross-site scripting&quot; --postgres: the logo, the new demo's write-up number, port, variants and database, five completed steps, ten files marked TODO(attack), how to run it, and how to undo it">
</p>
<p align="center"><sub>An example run, for <code>xss</code> with <code>--postgres</code>.</sub></p>

The new demo already builds, starts and passes the checks. The only thing missing is the
attack and its fix. Three options change what the generator creates:

| Option | Add it when | What it does |
| --- | --- | --- |
| `--script` | the attack is on the network or a protocol, not an HTTP request | creates a network demo instead of a web demo: a target and an attacker container on an internal network, and `verify.sh` ([details](#verification)) |
| `--postgres` | the attack needs a database | adds a PostgreSQL database and a job that fills it with data; web demos only |
| `--mitigated` | the fix only limits the damage | names the second variant `mitigated` instead of `safe` ([why](#names-and-numbers)) |

Every option is described in [the generator in detail](#the-generator-in-detail).

> [!TIP]
> To start over, `python scripts/remove_demo.py <topic>` undoes the generator.

### 4. Write the attack and the fix

Every place you need to fill in is marked `TODO(attack)`, and the generator lists the files.
To list the exact lines again:

```bash
git grep -n --untracked "TODO(attack)" -- demos/<topic>-demo docs/writeups README.md
```

Start with the code, in this order. The paths are inside `demos/<topic>-demo/`.

For a web demo:

1. `app/infrastructure/feature/vulnerable.py`: the flaw;
2. `app/infrastructure/feature/safe.py` (`mitigated.py` with `--mitigated`): the fix,
   behind the same interface;
3. `app/api/routers.py`: the route name;
4. with `--postgres`, the tables in `app/infrastructure/seed.py`;
5. `bruno/02-attack` and `bruno/03-defense`: the same payload, sent to both variants.

For a network demo (`--script`):

1. `app/target.py`: the service the attack targets, a placeholder TCP server until you
   replace it;
2. `compose.yaml` and `compose.safe.yaml`: the vulnerable and the fixed setting;
3. `attacker/Dockerfile` and `attacker/scripts/run-attack.sh`: the attack's tools and the
   attack itself;
4. `verify.sh`: what proves that the attack worked on one stack and failed on the other.

The rest of the markers are in the figures and the documentation, steps 6 and 7.
[The contract](#the-contract) lists everything a demo has to provide.

### 5. Run it and try the attack

```bash
cd demos/<topic>-demo
docker compose up --build
```

When the service is ready, its log shows the URL:

<p align="center">
  <img src="docs/assets/terminal/demo-up.png" width="600" alt="docker compose up: the database turns healthy, the seed job exits, and the service logs that the demo is ready at its address">
</p>
<p align="center"><sub>An example, for <code>sqli-demo</code>: yours shows your demo and its port.</sub></p>

- **Swagger UI**, at that URL, sends requests from the browser.
- **Bruno**: *Open Collection*, select `demos/<topic>-demo/bruno`, and run the whole
  collection. With Node.js installed, you can run it from the terminal:
  `cd bruno && npx @usebruno/cli run -r`.
- **Stop it** with `Ctrl+C`, then run `docker compose down`.

Change the code, run `docker compose up --build` again, and repeat until the attack works
on `vulnerable` and fails on the second variant.

A network demo has no URL. Run the attack against both stacks with `bash verify.sh` in the
demo's folder; it prints `PASS` or `FAIL` for each stack.

### 6. Draw the figures

The demo's README describes it at the four levels of the [C4 model](https://c4model.com/),
with one figure per level:

| Level | What the figure shows |
| --- | --- |
| 1: context | the system, who uses it, and what it depends on outside itself |
| 2: containers | what runs, each part in its own container, and the port published to the host |
| 3: components | the parts one request passes through: the vulnerable path and the fixed one |
| 4: code | the interface, and the two classes that implement it |

This is the only rule for figures. You can draw them in two ways.

**In the house style**, the repository's own look. The generator has already drawn
the four figures from its own code: for a web demo `routers.py`, `RunFeatureUseCase`, the
`Feature` port and its two classes, and the database with `--postgres`; for a network demo
the target, the attacker and the two compose files. Change them for your attack in the
four functions at the end of `docs/diagrams.py`: `context()`, `containers()`,
`components()` and `code_level()`. Then regenerate and check them:

```bash
python demos/<topic>-demo/docs/diagrams.py
python .claude/skills/house-style-figures/check_figures.py
```

The first command writes the four SVGs to `docs/`; open one in a browser to view it. The
second prints `all passed` when no label overlaps a line or a box.
[`figure-kit.svg`](.claude/skills/house-style-figures/figure-kit.svg) shows every element
with the function call that draws it.

> [!WARNING]
> Do not edit the house-style block at the top of `diagrams.py`, because the check compares
> it with the original, and do not edit the SVGs, because the next run overwrites them.

An AI coding agent can write the drawing code for you. Describe your demo, or point the
agent at your code, and ask it to redraw the figures in the house style. The style, its
rules and its checks are documented for agents in
[`.claude/skills/house-style-figures/`](.claude/skills/house-style-figures/SKILL.md).
Claude Code loads them as a skill, and other agents find them through
[`AGENTS.md`](AGENTS.md). Review the result like your own code: every box must exist in
your demo, and the red path must be the path the attack really takes.

**In a tool of your choice**, such as [draw.io](https://www.drawio.com/) or
[Excalidraw](https://excalidraw.com/):

1. Delete `docs/diagrams.py`; it only draws the house-style figures.
2. Export each figure as SVG or PNG to `docs/`, and point the README's four images to them.
3. Keep the figures editable. In draw.io, save as *Editable Vector Image* (`.drawio.svg`);
   in Excalidraw, export with *Embed scene* turned on. In both cases, one file contains the
   image and its source.
4. Give each figure a solid background. GitHub shows the README in a light and a dark
   theme, and lines on a transparent background disappear in one of them.

> [!IMPORTANT]
> In both cases, keep the four **Level 1** to **Level 4** lead-ins in the README.
> `check_repo.py` uses them to find the levels, and fails unless they are in order and each
> has an image.

### 7. Write the documentation

1. **The demo's `README.md`**: the generator created it from
   [`docs/templates/demo-readme.md`](docs/templates/demo-readme.md). Keep its sections and
   their order, and fill in how to run the demo and what to try, with the real defaults
   from the code.
2. **The write-up**, `docs/writeups/NN-<topic>.md`: the attack, why it works, the fix, and
   what the demo does not cover, with the classification table (OWASP Top 10, CWE, CIA).
3. **The row in the root `README.md`**: the generator added it; write its two descriptions.

More in [the contract](#documentation).

### 8. Check it

One command runs the same checks as CI, except the image builds:

```bash
python scripts/lab.py check --title "feat(<topic>-demo): <summary>"
```

<p align="center">
  <img src="docs/assets/terminal/lab-check.png" width="600" alt="python scripts/lab.py check: the repository conventions, ruff in scripts and docs and in the changed demo, and the pull request title all pass">
</p>
<p align="center"><sub>An example run, on a branch that changes <code>sqli-demo</code>.</sub></p>

It fails while any `TODO(attack)` marker is left, and lists each one. `--title` checks the
title you plan to give the pull request ([the format](#the-pull-request-title)).

### 9. Commit and push

```bash
git add -A
git commit -m "feat(<topic>-demo): <summary>"
git push -u origin feat/<topic>-demo
```

> [!NOTE]
> You can commit as often as you like, with any message. The pull request is squash-merged,
> so only its title ends up on `main`. If the branch has a single commit, GitHub suggests
> its message as the title, so writing it in the title format saves a step.

### 10. Open the pull request

1. Open your fork on GitHub and click **Compare & pull request**. The base is
   `nemanjaASE/mithridates`, branch `main`; the other side is your branch.
2. **Title**: the one you checked in step 8.
3. **Description**: a few sentences under *What this changes*. Go through the
   [checklist](#before-you-open-a-pull-request): tick the items that apply and **delete**
   the ones that do not, because an unticked box fails the check.
4. Click **Create pull request**, or **Create draft pull request** if the work is not
   finished and you want feedback first.

The checks take a few minutes. Until you have had a pull request merged, GitHub holds them
until a maintainer clicks **Approve and run**, and the pull request shows *workflows awaiting
approval*; that is normal. Each check ends with ✔ or ✘ and a **Details** link to its log.
If a check fails, open Details, fix the problem, and push to the same branch. The pull
request updates automatically.

A maintainer then reviews the pull request. Reply to the comments or push changes the same
way. After approval, the maintainer squash-merges it.

### 11. After the merge

Update your fork and clean up:

```bash
git switch main
git pull upstream main
git push origin main
git branch -D feat/<topic>-demo
python scripts/lab.py clean
```

> [!NOTE]
> The branch is deleted with `-D` because a squash merge creates a new commit, so git does
> not see the branch as merged. `lab.py clean` stops the demos and removes images you no
> longer need.

<p align="center"><img src="docs/assets/meander.svg" alt="" width="100%"></p>

## <img src="docs/assets/icons/pull-request.svg" width="30" height="23" alt="">Your first pull request

New to git, or to pull requests? Start here, before a demo. You add one line with your name
to [`CONTRIBUTORS.md`](CONTRIBUTORS.md), and that small change goes through every step a
demo does: the fork, a branch, a commit, the checks, the review and the merge.

You need Git, Python, uv and a GitHub account from [What you need](#what-you-need). Docker
is not needed yet. In the commands below, replace `<you>` with your GitHub username,
including the angle brackets.

1. **Fork and clone.** Click **Fork** at the top of
   [the repository's page](https://github.com/nemanjaASE/mithridates), then:

   ```bash
   git clone https://github.com/<you>/mithridates.git
   cd mithridates
   git remote add upstream https://github.com/nemanjaASE/mithridates.git
   ```

   [Step 1 of adding a demo](#1-fork-and-clone) explains what a fork, a clone and
   `upstream` are.

2. **Create a branch.**

   ```bash
   git switch -c docs/add-<you>
   ```

3. **Add your line.** Open `CONTRIBUTORS.md` in any text editor and add a line in the same
   form as the others, in alphabetical order of username:

   ```markdown
   - [@<you>](https://github.com/<you>): your name
   ```

   The name is optional. Write it in Latin letters: everything in the repository is in
   English, and the checks fail on Cyrillic. Letters such as `ć`, `š` and `ž` are fine.

4. **Check it.** This runs the same checks as CI, and checks the title you will give the
   pull request:

   ```bash
   python scripts/lab.py check --title "docs: add <you> to the contributors"
   ```

5. **Commit and push.** The first time you commit on a computer, tell git who you are. It
   writes your name and email into every commit, and the history is public, so use the
   private address GitHub gives you. Copy it from
   [Settings → Emails](https://github.com/settings/emails), under *Keep my email addresses
   private*; it looks like `<id>+<you>@users.noreply.github.com`.

   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "<id>+<you>@users.noreply.github.com"
   ```

   Then commit and push:

   ```bash
   git add CONTRIBUTORS.md
   git commit -m "docs: add <you> to the contributors"
   git push -u origin docs/add-<you>
   ```

   The first push asks you to sign in to GitHub. Git for Windows opens a browser window for
   it. If git asks for a password instead, give it a
   [personal access token](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens):
   GitHub does not accept your account password here.

6. **Open the pull request.** Open your fork on GitHub and click **Compare & pull request**.
   - **Title:** the one you checked in step 4.
   - **Description:** a sentence under *What this changes*, such as *Adds me to
     CONTRIBUTORS.md as my first contribution.* Tick the two checklist items by changing
     `[ ]` to `[x]`, and delete the *Adding a demo* block: an unticked box fails a check.
   - Click **Create pull request**.

7. **Watch the checks.** Until you have had a pull request merged, GitHub holds the checks
   until a maintainer clicks **Approve and run**, and the pull request shows *workflows
   awaiting approval*. That is normal, not something you broke. Once they run, they take a
   few minutes, and each ends with ✔ or ✘ and a **Details** link to its log. If one fails,
   fix the problem, then `git add`, `git commit` and `git push` again: the pull request
   updates itself.
   [When something goes wrong](#when-something-goes-wrong) lists the usual causes.

8. **The review.** A maintainer reads the change, and may ask for something in a comment.
   Reply, or push a fix the same way. After approval, the pull request is merged, and
   within a day your avatar joins the [contributors](README.md#contributors) at the foot of
   the README.

9. **Clean up.** Bring your fork up to date and delete the branch:

   ```bash
   git switch main
   git pull upstream main
   git push origin main
   git branch -D docs/add-<you>
   ```

   [Step 11 of adding a demo](#11-after-the-merge) explains why the branch is deleted
   with `-D`.

You have now been through the whole process. The next step is an issue labelled
[*good first issue*](https://github.com/nemanjaASE/mithridates/labels/good%20first%20issue),
or [a demo of your own](#add-a-demo-step-by-step).

<p align="center"><img src="docs/assets/meander.svg" alt="" width="100%"></p>

## <img src="docs/assets/icons/file.svg" width="30" height="23" alt="">A small fix, straight on GitHub

For a typo or a sentence, you do not need to install anything:

1. Open the file on GitHub and click the pencil icon, **Edit this file**. GitHub creates the
   fork for you.
2. Make the change, then click **Commit changes…** and **Propose changes**. GitHub creates
   the branch.
3. Give the pull request a title in the form `docs: <summary>`, or
   `docs(<topic>-demo): <summary>` for a change inside one demo, and click
   **Create pull request**.

The same checks run as for any other pull request.

<p align="center"><img src="docs/assets/meander.svg" alt="" width="100%"></p>

## <img src="docs/assets/icons/wrench.svg" width="30" height="23" alt="">When something goes wrong

| What you see | What to do |
| --- | --- |
| **Pull request format** is red | The title or the description is wrong; Details says which. Edit them on the pull request page, and the check runs again automatically |
| **Conventions** or **Lint** is red | Run `python scripts/lab.py check`. It prints the same problems, each with its file |
| **Build** is red | Run `docker compose build` in the demo's folder and read the first error |
| `Author identity unknown` or `Please tell me who you are` on `git commit` | Git does not know your name and email yet. Set them as in step 5 of [your first pull request](#your-first-pull-request), then commit again |
| `GH007: Your push would publish a private email address` | The commit carries the email you keep private on GitHub. Set `user.email` to your `noreply` address as in step 5 of [your first pull request](#your-first-pull-request), run `git commit --amend --reset-author --no-edit`, and push again |
| *This branch has conflicts* | Someone else merged a change to the same lines, usually a row in `README.md`. See below |
| `Cannot connect to the Docker daemon` | Docker is installed but not running: start Docker Desktop |
| `port is already allocated` | Another program or demo uses the port: `python scripts/lab.py status` shows what is running |
| `uv: command not found` | Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then open a new terminal |
| Anything else | Ask in the pull request, or [open an issue](https://github.com/nemanjaASE/mithridates/issues/new/choose), with the command and its output |

**Resolving a conflict.** Merge the latest changes from `upstream`:

```bash
git fetch upstream
git merge upstream/main
```

Git marks each conflict with `<<<<<<<`, `=======` and `>>>>>>>`. Keep both versions (in a
table, both rows), delete the markers, then run:

```bash
git add -A
git commit -m "merge main"
git push
```

> [!TIP]
> If another demo uses the same port, `lab.py check` reports it. Change your demo to the
> next free port in `compose.yaml` and in its `PUBLIC_URL`.

<p align="center"><img src="docs/assets/meander.svg" alt="" width="100%"></p>

## <img src="docs/assets/icons/book.svg" width="30" height="23" alt="">Reference

The steps above link here. Each part is folded: open the one a step points you to.

### The generator in detail

<details>
<summary>What it creates, every option, and how to undo it</summary>

```bash
python scripts/new_demo.py <topic> --title "<Attack name>" [--mitigated] [--postgres]
python scripts/new_demo.py <topic> --title "<Attack name>" --script [--mitigated]
```

Without `--script`, it creates a web demo (`verify: bruno`) from `scripts/demo_template/`:

- a compose file and a Dockerfile, already hardened;
- a layered FastAPI application with login, error handling and security headers;
- the Bruno folders, the README, and C4 figures of the generated code, to redraw for your
  attack.

With `--script`, it creates a network demo (`verify: script`) from
`scripts/demo_template_script/`:

- `compose.yaml` and `compose.safe.yaml`: a hardened target and an attacker container on an
  internal network, with no port published;
- a placeholder target, `app/target.py`, and an attacker image with `run-attack.sh`;
- `verify.sh`, which already passes against the placeholder, the README, and C4 figures.

Either way, it also creates the write-up in `docs/writeups/`, picks the next number (and
port, for a web demo), and adds the demo to `docker-compose.yml`, `README.md` and
`docs/README.md`.

| Option | What it does |
| --- | --- |
| `--title` | the attack's name; the write-up's file name is based on it |
| `--script` | a network demo instead of a web demo |
| `--mitigated` | names the second variant `mitigated` instead of `safe` (see [names and numbers](#names-and-numbers)) |
| `--postgres` | adds a database, a read-only application account and a seed job; not with `--script` |
| `--port` | a port other than the next free one; not with `--script` |

The parts left for you are marked `TODO(attack)`. `scripts/check_repo.py`, which
`lab.py check` runs, fails while any marker is left and lists each one:

<p align="center">
  <img src="docs/assets/terminal/check-repo.png" width="760" alt="scripts/check_repo.py right after the generator: sqli-demo and promptinj-demo pass, xss-demo and the repository fail on the TODO(attack) markers still left">
</p>

To undo the generator, after a trial run or to start again with other options:

```bash
python scripts/remove_demo.py <topic> [--yes]
```

It deletes the demo's folder and its write-up, and restores the three files the generator
changed. It lists what it will remove and asks for confirmation; `--yes` skips the
question. It does not touch Docker: `python scripts/lab.py clean` stops the demo and
removes its image.

The generator is a starting point, not a requirement. A demo can change its structure or
use another language; [the contract](#the-contract) is what counts.

</details>

### Names and numbers

<details>
<summary>Number, port, prefix, folder, image and containers, and the name of the second variant</summary>

Every demo has a number, and a demo with an HTTP API also has a port and an environment
prefix. The generator picks the next free values. Without it, take the next number after
the last write-up in `docs/writeups/` and the next port after the last one in the table of
demos in [`README.md`](README.md).

| | Rule | Example |
| --- | --- | --- |
| **Number** | the next write-up number | `01` |
| **Port** | the next free port on the host, for a demo with an HTTP API | `8001` |
| **`.env` prefix** | the topic in capitals, for a demo with settings in `.env` | `SQLI_` |
| **Folder** | `demos/<topic>-demo/` | `demos/sqli-demo/` |
| **Image** | `mithridates/<topic>-demo:local` | `mithridates/sqli-demo:local` |
| **Containers** | `<topic>-demo`, `<topic>-db`, `<topic>-seed`, or `<topic>-<role>` for a demo without a main service | `sqli-demo`, `sqli-db`; `ics-broker` |

**Name the second variant accurately.** The first variant is always `vulnerable`. Name the
second one after what the fix does:

| Name | Use it when the fix | Route in a web demo | Example |
| --- | --- | --- | --- |
| `safe` | removes the cause | `/api/v1/safe/…` | `sqli-demo`: parameterized queries make the injection impossible |
| `mitigated` | only limits the damage | `/api/v1/mitigated/…` | `promptinj-demo`: the model can still be hijacked, but it has nothing to leak |

</details>

### The layout

<details>
<summary>The folders of a web demo and a network demo, and the files outside them</summary>

A web demo (`verify: bruno`):

```
demos/<topic>-demo/
├── compose.yaml          # the whole demo: the application, and its database if it has one
├── .env.example          # every variable compose.yaml reads, commented out
├── Dockerfile
├── pyproject.toml        # and uv.lock
├── <package>/            # or src/<package>/; either layout works, be consistent
├── bruno/                # the request collection
└── docs/                 # the figures the README shows
```

A network demo (`verify: script`) has no `bruno/` folder. Instead it has a second stack,
the attacker, and the script:

```
demos/<topic>-demo/
├── compose.yaml          # the vulnerable stack
├── compose.safe.yaml     # the fixed stack
├── verify.sh             # runs the attack against both stacks
├── Dockerfile            # the target's image
├── pyproject.toml        # and uv.lock
├── app/                  # the target
├── attacker/             # the attacker's image and scripts
└── docs/                 # the figures the README shows
```

Outside the demo's folder, a contribution only changes these files:

```
docker-compose.yml           # one line: - demos/<topic>-demo/compose.yaml
README.md                    # one row in the table of demos
docs/
├── README.md                # one row in the table of write-ups
├── writeups/NN-<topic>.md   # your write-up
├── templates/               # writeup.md and demo-readme.md: copied, never edited for one demo
└── assets/                  # the repository's logo, banner and icons
```

To see a finished demo, start with `sqli-demo`. It is the smallest: a flat package, raw SQL
and no ORM.

</details>

### The contract

What every demo provides, so that any two demos can be compared side by side.

#### Two variants, one interface

<details>
<summary>How the two variants differ, and how little</summary>

The vulnerable and the fixed implementation are interchangeable: they have the same
interface and the same caller, and the path selects one of them. Both implement one port,
and the composition root creates both:

```python
authenticators = {
    Variant.VULNERABLE: VulnerableSqlAuthenticator(legacy_db),
    Variant.SAFE: SafeSqlAuthenticator(app_db),
}
```

**Switching the variant must not change anything except the flaw being demonstrated.** A
reader should be able to diff the two adapters and see the whole difference.

A **`verify: script`** demo uses two stacks instead of two code paths: `compose.yaml` is the
vulnerable configuration and `compose.safe.yaml` the fixed one. The two are identical except
for the lines that fix the flaw. In `ics-demo`, the diff is the two broker configs.

</details>

#### Running

<details>
<summary>Starting a demo, hardening, and the database</summary>

- A web demo starts with `docker compose up --build <topic>-demo`, and a `verify: script`
  demo with `docker compose up --build` in its folder. Nothing has to be installed or
  configured on the host first, and there is no separate setup step.
- Every container built from the repository is hardened with the `x-hardening` anchor:
  non-root, `read_only`, `cap_drop: [ALL]`, `no-new-privileges`. The only exception is the
  attacker container of a `verify: script` demo (see [Verification](#verification)).
- A demo has a database only when its attack needs one. In that case:
  - a **one-off seed job** holds the admin credentials and loads the schema and the data.
    The application never receives these credentials, and does not start until the seed
    job has finished (`condition: service_completed_successfully`);
  - the data is stored in `tmpfs`, so every start uses the same data and `down` leaves
    nothing behind;
  - the database runs on an `internal` network, with no port published to the host.

</details>

#### HTTP

<details>
<summary>Routes, errors, status codes and tokens</summary>

These rules apply to `verify: bruno` demos, which the attacker reaches over HTTP.

- Every route starts with `/api/v1`.
- Every error has the same format: a generic message plus an `error_id` that matches the
  server log entry. Submitted input is never returned in the response (a `422` that
  contains the password is a bug), and error messages from the database or the model never
  reach the client.
- Routes use `fastapi.status` constants and declare the status codes they can return, so
  the Swagger page is accurate.
- Tokens use the OAuth 2.0 response format (`access_token`, `token_type`, `expires_in`),
  and an unknown user and a wrong password get the same `401`.

</details>

#### Security around the lesson

<details>
<summary>Least privilege, secrets, the audit log and debug output</summary>

The vulnerable part is limited to one place, an adapter or a config file, and its
docstring or comment says so. Everything else is implemented securely, so the demo shows the
effect of that one flaw:

- **Least privilege** for every database account. The vulnerable path may use an
  over-privileged account if that is part of the attack; the write-up then says so.
- **Secrets have no default value in code.** They are required environment variables,
  checked at startup, and a missing one stops the process. Compose supplies the lab values.
- **An audit log** of security decisions, with input escaped before it is written
  (`sanitize_for_log`), so an attacker cannot forge a log line. Passwords and tokens are
  never logged.
- **Debug output is off by default** and enabled with an environment variable. Showing the
  executed SQL or the prompt sent to the model would be an information disclosure in a real
  application. An exception needs a reason in the demo's README: `promptinj-demo` leaves its
  trace on, because the trace, not the model's wording, shows whether the attack worked.

</details>

#### Verification

<details>
<summary>The Bruno collection or <code>verify.sh</code></summary>

Every demo has an automated check that its attack works on the vulnerable version and fails
on the fixed one. `x-mithridates.verify` in `compose.yaml` sets how the check is written:

| `verify` | The check | For |
| --- | --- | --- |
| `bruno` (default) | a [Bruno](https://www.usebruno.com/) collection of HTTP requests in `bruno/` | web and API attacks, where the attack is a request and the result is in the response |
| `script` | a `verify.sh` in the demo's folder | a network or protocol attack that cannot be sent as an HTTP request, such as the packet sniffing in `ics-demo` |

**`verify: bruno`.** The collection in `bruno/` has these folders:

| Folder | Contents |
| --- | --- |
| `00-environments` | the service is up, and the seeded data matches what the demo describes |
| `01-auth` | a valid login, a rejected login, and the owner of a token |
| `02-…`, `03-…` | the attack **succeeding**, and the **same** payloads failing |
| `04-hardening` | the controls around it: invalid tokens, wrong methods, oversized input, headers |

The names `00`, `01` and `04` are fixed; `02` and `03` are named after the demo.
`sqli-demo` uses `02-attack` and `03-defense`: one feature, with the same payloads sent to
both routes. `promptinj-demo` has two features, so it uses `02-assistant` and `03-agent`,
each with its own attack and defense. In both cases, the same input succeeds on one route
and fails on the other.

Every request has a `docs` block that describes what it checks, and an assertion, so the
whole collection runs without manual steps. Where the result is not deterministic,
**assert on the control, not on the output**: `promptinj-demo` checks the retrieval scope and
the tool decision, never the model's wording.

CI also runs the collection ([`bruno.yml`](.github/workflows/bruno.yml)): it starts the demo
with `docker compose up` and sends every request, on every pull request. A demo that would
slow down every pull request, for example because it downloads a model, can run less often.
It declares this at the top of its `compose.yaml`, with a reason for the reviewer. For
example, `promptinj-demo`:

```yaml
x-mithridates:
  bruno-in-ci: on-change
  reason: >-
    every run downloads about 2 GB of models and answers on CPU, about 3 minutes against
    under one for sqli-demo; on every pull request, a change that never touches this demo
    would wait for it, and fail whenever the model registry is down
```

The collection then runs when a pull request changes the demo, every Monday, and on manual
runs. Without this setting, it runs on every pull request.

**`verify: script`.** The demo has:

- `compose.yaml` with the vulnerable stack, and `compose.safe.yaml` with the fixed one;
- `verify.sh`, which starts each stack, runs the attack, and fails if the attack does not
  work on the vulnerable stack or still works on the fixed one;
- no access from outside: every network is `internal`, and no port is published to the host.

Because of that isolation, the attacker container does not have to be hardened. It can keep
the capabilities its attack needs, such as raw sockets for sniffing.

`check_repo.py` checks these files, and CI builds the images. **The attack itself does not
run in CI**, because network attacks are not reliable on a shared CI runner. Run it yourself
before you open a pull request:

```bash
cd demos/<topic>-demo && bash verify.sh
```

</details>

#### Documentation

<details>
<summary>The write-up, the README, the figures</summary>

- **The write-up** in `docs/writeups/NN-<topic>.md`, based on
  [`docs/templates/writeup.md`](docs/templates/writeup.md). The classification table
  (OWASP Top 10, CWE, CIA) goes in the write-up, not in the service README.
- **The service README**, based on [`docs/templates/demo-readme.md`](docs/templates/demo-readme.md).
  The template defines the sections and their order, which `check_repo.py` enforces. The
  README explains how to run the demo and what to try, with the real defaults from the code.
- **Figures** follow the **C4 model**: `## How it works` shows the demo at its four levels
  (context, containers, components and code) in that order, each with a figure. You can draw
  them in the house style or in any tool, as described in [step 6](#6-draw-the-figures).
- Everything is written in **English**.

</details>

#### Tooling

<details>
<summary>Ruff, mypy and the Python versions</summary>

`pyproject.toml` contains the `[tool.ruff]` and `[tool.mypy]` blocks the generator writes.
Two lines change per demo: `known-first-party` is your package name, and a `src/`
layout also needs `mypy_path = "src"`. `uv run ruff check .` must pass. mypy is for your
editor; CI does not fail on mypy errors.

**Python versions.** The demos run on the newest Python release that is at least one year
old, so every library has wheels for it; today that is 3.14. Each October the demos move to
the next one: change the `FROM` line in the `Dockerfile`, `requires-python`, ruff's
`target-version` and mypy's `python_version`, then run `uv lock`. The scripts in
`scripts/` do not run in Docker, but on the Python installed on your computer. So they
work on every Python release that still gets
[security fixes](https://devguide.python.org/versions/), today 3.11 and newer.
`OLDEST_PYTHON` in `scripts/terminal.py` and in `ci.yml`, and `target-version` in
`.ruff.toml`, enforce this.

</details>

### Continuous integration

<details>
<summary>Every check a pull request runs, and how to run them yourself</summary>

Every pull request runs [`ci.yml`](.github/workflows/ci.yml) and
[`pull-request.yml`](.github/workflows/pull-request.yml):

| Check | What it verifies |
| --- | --- |
| **Conventions** | `scripts/check_repo.py`: the files a demo provides for its verify mode (the Bruno folders, or a safe stack and `verify.sh`), the README sections and their order, the four C4 levels, that any published port is bound to `127.0.0.1` and belongs to its demo, that a web demo's containers are hardened, that no secret has a default value in code, that `.env.example` lists exactly the variables `compose.yaml` reads, that no `TODO(attack)` marker is left, and that no document links to a missing path |
| **Lint** | `uv run ruff check .` in each demo. The list of demos is read from the folder names, so a new demo is covered without changing the workflow |
| **Build** | the compose files are valid, and every image builds |
| **Bruno** | every `verify: bruno` demo starts, and its Bruno collection passes ([`bruno.yml`](.github/workflows/bruno.yml)). A demo marked `on-change` runs only when the pull request changes it; see [Verification](#verification) |
| **Demo generator** | `scripts/new_demo.py` generates three demos, a plain web demo, one with a database and a network demo, on Python 3.11, the oldest version the scripts support. Each must follow the contract, pass lint and build, and `check_repo.py` must report the markers left in them. `scripts/remove_demo.py` then removes all three, and must restore the checkout exactly |
| **Pull request format** | `scripts/check_pr.py`: the title has the [expected format](#the-pull-request-title), `## What this changes` describes the change, and no checklist item is unticked. It runs again when you edit the title or the description |

Run all of them except the builds and the verification with one command before you push:

```bash
python scripts/lab.py check
```

For the verification, start your demo and run its check: send the Bruno collection as in
[step 5](#5-run-it-and-try-the-attack), or, for a `verify: script` demo, run `verify.sh`
in the demo's folder. To run every Bruno collection on GitHub's machines, start
[Bruno](.github/workflows/bruno.yml) manually from the Actions tab. Nothing is published or
deployed from this repository.

</details>

### The pull request title

<details>
<summary>Types, scopes and examples</summary>

Pull requests are squash-merged, so the title becomes the commit message on `main`. It
follows [Conventional Commits](https://www.conventionalcommits.org): `type(scope): description`.

| Type | When |
| --- | --- |
| `feat` | a new demo, or a new capability in an existing demo |
| `fix` | something that does not work as documented. The flaw in the vulnerable variant is intended, not a bug |
| `docs` | READMEs, write-ups and this file, with no code changes |
| `test` | the Bruno collections, or a demo's `verify.sh` |
| `refactor` | code restructured without changing its behaviour |
| `style` | formatting only |
| `perf` | the same behaviour, faster |
| `build` | Dockerfiles, compose files, dependencies |
| `ci` | `.github/` and `scripts/` |
| `chore` | anything else |
| `revert` | undoes an earlier change. The title written by GitHub's **Revert** button is accepted as is |

The scope is optional. If used, it is a demo's folder name (`sqli-demo`), or `deps`,
`scripts` or `house-style`. A `!` before the colon marks a breaking change to how a demo is
run or called: a route, a port, a variable. The description starts in lowercase, has no full
stop, and the whole title is at most 72 characters. Examples:

```text
feat(xss-demo): reflected XSS on the search page
docs(sqli-demo): name both database accounts in the write-up
fix(sqli-demo)!: the login route moves to /api/v2
ci(deps): bump actions/checkout from 7.0.1 to 7.1.0
```

Check your title before you open the pull request:

```bash
python scripts/lab.py check --title "<type>(<scope>): <summary>"
```

</details>

### Before you open a pull request

- [ ] The demo starts from a clean checkout (`docker compose up --build`), and
      `docker compose down` leaves nothing behind.
- [ ] The attack works on the vulnerable variant and fails on the fixed one, and the demo's
      verification shows both: the Bruno collection with the same payload, or `verify.sh`.
- [ ] `python scripts/lab.py check` passes.
- [ ] Every default in the README matches the code, and every path and identifier in the
      documentation exists.
- [ ] The write-up says whether the attack has a real **fix** or only **mitigations**, and
      what the demo does not cover.
- [ ] No secret has a default value in code, and nothing is published to the host except
      the demo's own HTTP port, if it has one.
- [ ] The demo is listed in the root `docker-compose.yml`, in the table of demos in
      [`README.md`](README.md), and in [`docs/README.md`](docs/README.md). The generator
      adds all three; the row in `README.md` still needs its two descriptions.
