<p align="center">
  <img src="docs/assets/logo.svg" alt="Mithridates logo: a drop of poison above a Greek eye-cup with one red and one green eye" width="140">
</p>

<h1 align="center">
  <img src="docs/assets/wordmark.svg" alt="Mithridates" width="400">
</h1>

<p align="center"><b>Small, controlled doses of real attacks.</b></p>

<p align="center">
  <a href="https://github.com/nemanjaASE/mithridates/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/nemanjaASE/mithridates/ci.yml?branch=main&style=flat-square&label=CI" alt="CI status"></a>
  <img src="https://img.shields.io/badge/demos-3-0a7ea4?style=flat-square" alt="3 demos">
  <img src="https://img.shields.io/badge/Python-3.14-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.14">
  <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/PostgreSQL-18-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL 18">
  <img src="https://img.shields.io/badge/Ollama-LLM-000000?style=flat-square&logo=ollama&logoColor=white" alt="Ollama LLM">
  <img src="https://img.shields.io/badge/MQTT-660066?style=flat-square&logo=mqtt&logoColor=white" alt="MQTT">
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/uv-DE5FE9?style=flat-square&logo=uv&logoColor=white" alt="uv">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-8b949e?style=flat-square" alt="MIT license"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/contributions-welcome-3fb950?style=flat-square" alt="contributions welcome"></a>
</p>

Mithridates is a set of small, deliberately vulnerable demos for teaching security. Each
demo contains a working exploit and its fix and runs locally in Docker. You run the same
attack against both versions and compare the results.

The project is named after Mithridates VI of Pontus, who took small doses of poison to
build up immunity to it.

<p align="center"><img src="docs/assets/meander.svg" alt="" width="100%"></p>

## <img src="docs/assets/icons/zap.svg" width="30" height="23" alt="">The idea

Each demo runs on its own and contains two versions of the same feature, one vulnerable
and one fixed. Apart from the flaw, the two versions are identical, so you can run the same
attack against both and compare the outcomes:

<p align="center">
  <img src="docs/assets/banner.svg" alt="The same attack run against a vulnerable and a fixed version of each demo, with two different outcomes" width="100%">
</p>

Each demo also has a write-up that covers what the attack achieves, why it works, how it is
fixed, and what the demo does not cover.

A working exploit on its own only shows how to break something. Next to the fixed version,
which differs in one place, you also see why it works.

---

## <img src="docs/assets/icons/layers.svg" width="30" height="23" alt="">What is in here

| # | Demo | Port | The attack | The fix / mitigation |
|---|------|------|------------|----------------------|
| 01 | [**sqli-demo**](demos/sqli-demo/README.md) | `:8001` | User input is concatenated into a SQL query: `admin'--` returns an admin token without a password, and `UNION` extracts secrets through the token claims | Parameterized queries, so input cannot be interpreted as SQL |
| 02 | [**promptinj-demo**](demos/promptinj-demo/README.md) | `:8002` | A question overrides the verified identity, so the assistant discloses another account or calls a tool on it | Least privilege: data the model never receives cannot leak |
| 03 | [**ics-demo**](demos/ics-demo/README.md) | none | An attacker on the plant network captures the unencrypted MQTT traffic, reads the broker password from a packet, and sends a command that opens a valve | TLS on the broker, so the password is never sent in clear text, plus a per-client ACL as defense in depth |
| 04 | *your demo* | `:8003` | — | [Add one](CONTRIBUTING.md) |

> **Not every attack has a real fix.** Some can be fixed at the root cause. For others, the
> best available defense only reduces the likelihood and the impact. Each write-up states
> which case applies, because it determines how far the defense can be trusted.

---

## <img src="docs/assets/icons/wrench.svg" width="30" height="23" alt="">Requirements

All demos run in containers, so the host only needs Docker.

<details>
<summary><b>What the host needs</b></summary>

| | |
| --- | --- |
| **Docker with Compose v2.20 or newer** | The root `docker-compose.yml` uses `include`, which older Compose versions do not support. Check the version with `docker compose version`. |
| **A running Docker daemon** | Installing the CLI is not enough: Docker Desktop or `dockerd` must be running. A stopped daemon results in a connection error, not a "command not found" error. |
| **Internet access for the first build** | Base images, dependencies and models are downloaded on the first build. After that, a demo runs offline. |
| **A free port per demo** | A demo with an HTTP API publishes one port on `127.0.0.1`; the table above lists them. `port is already allocated` means another process uses the port. A demo that runs entirely on an internal network publishes no port. |
| **Disk space** | A few hundred MB for a demo without a model. Several GB for a demo that runs a local model (model-server image plus weights) or for `ics-demo` (a Kali Linux attacker image); each demo's README lists its size. |

No Python, database or language runtime is needed on the host. Each demo includes what it
needs in its own image. Linux, macOS and Windows are supported.

Optional tools: `curl` and `jq` for the checks in the READMEs,
[Bruno](https://www.usebruno.com/) to run the request collections, and
[uv](https://docs.astral.sh/uv/) to run the linter outside a container.

</details>


---

## <img src="docs/assets/icons/book.svg" width="30" height="23" alt="">What you should know

No security background is required. Each demo explains its attack from the start. You need
basic terminal skills and should be able to read short Python functions and shell scripts.
Other topics are introduced where they are used, and the tables below link to learning
resources.

<details>
<summary><b>Where to learn each technology</b></summary>

**To run the demos**

| Topic | Where it is used | Where to learn it |
| --- | --- | --- |
| Docker and Compose | every demo is started with `docker compose up` | [Docker: Get started](https://docs.docker.com/learn/) · [Compose overview](https://docs.docker.com/compose/) |
| HTTP and JSON | every request to a demo with an HTTP API, sent with Bruno or `curl` | [MDN: An overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) |
| Bruno | the request collections in each `bruno/` folder | [Bruno documentation](https://docs.usebruno.com/) |
| MQTT | the broker, the plant and the console in `ics-demo` | [HiveMQ: MQTT Essentials](https://www.hivemq.com/mqtt/) |

**To follow the code**

| Topic | Where it is used | Where to learn it |
| --- | --- | --- |
| Python | every demo | [The Python Tutorial](https://docs.python.org/3/tutorial/) |
| FastAPI | the HTTP layer of `sqli-demo` and `promptinj-demo` | [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) |
| SQL and PostgreSQL | the queries in `sqli-demo` | [PostgreSQL tutorial](https://www.postgresql.org/docs/current/tutorial.html) |
| JSON Web Tokens | the token returned by every login | [Introduction to JSON Web Tokens](https://www.jwt.io/introduction) |
| LLMs and RAG | how `promptinj-demo` builds an answer | [Prompt Engineering Guide: RAG](https://www.promptingguide.ai/techniques/rag) · [Ollama](https://github.com/ollama/ollama/blob/main/README.md) · [LangChain](https://docs.langchain.com/) |
| Packet capture | the sniffing in `ics-demo`, with `tshark` | [Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html_chunked/) |

**To learn more about the attacks**

| Topic | Where to learn it |
| --- | --- |
| SQL injection | [PortSwigger Web Security Academy: SQL injection](https://portswigger.net/web-security/sql-injection) (free, with hands-on labs) |
| Attacks on LLM applications | [PortSwigger Web Security Academy: Web LLM attacks](https://portswigger.net/web-security/llm-attacks) |
| Attacks on industrial control systems | [MITRE ATT&CK for ICS](https://attack.mitre.org/matrices/ics/), which lists the techniques used in `ics-demo`: Network Sniffing, Adversary-in-the-Middle, Unauthorized Command Message |
| General references | [OWASP Top 10](https://top10.owasp.org/2025/) · [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) |
| Write-ups for these demos | [`docs/writeups/`](docs/writeups/), one per demo |

</details>


---

## <img src="docs/assets/icons/play.svg" width="30" height="23" alt="">Running a demo

All demos are started with Docker Compose.

The root `docker-compose.yml` defines no services. It only includes the compose file of
each demo. A demo with an HTTP API names its main service after its folder, so you start it
with the folder name from the table above:

```bash
docker compose up --build <demo-name>   # one demo and its dependencies
docker compose up --build               # every demo
docker compose down                     # stop every demo
```

For example, `docker compose up --build sqli-demo` prints the URL in the log once the demo
is ready:

<p align="center">
  <img src="docs/assets/terminal/demo-up.png" width="640" alt="docker compose up --build sqli-demo: the database turns healthy, the seed job exits, and the service logs that sqli-demo is ready at http://127.0.0.1:8001/docs">
</p>

Each demo can also be started from its own folder, without the root file:

```bash
cd demos/<demo-name> && docker compose up --build
```

**Cleaning up.** `docker compose down` stops a demo but keeps the images it built. To list
and remove what the lab leaves in Docker:

```bash
python scripts/lab.py status   # containers, images and model volumes, with leftovers marked
python scripts/lab.py clean    # stop every demo and remove leftover images
```

`clean` takes options:

```bash
python scripts/lab.py clean --all       # also remove the images of the existing demos
python scripts/lab.py clean --models    # also remove the downloaded models
python scripts/lab.py clean --dry-run   # only print what would be removed
```

<p align="center">
  <img src="docs/assets/terminal/lab-status.png" width="560" alt="python scripts/lab.py status: three containers of sqli-demo, two running and one exited, three images with xss-demo marked as a leftover, and the model volume">
</p>

---

## <img src="docs/assets/icons/shield.svg" width="30" height="23" alt="">What every demo has in common

All demos follow the conventions below, which makes them easy to compare. A new demo must
follow them too, and [**CONTRIBUTING.md**](CONTRIBUTING.md) describes each one in detail.

| | |
| --- | --- |
| **Two variants, one interface** | The vulnerable and the fixed implementation use the same port/interface and are selected in the path (`/api/v1/{vulnerable\|safe}/…`). When the flaw is in configuration rather than code, they run as two stacks, `compose.yaml` and `compose.safe.yaml`. Switching the variant must not change anything else. |
| **One command to run** | A `compose.yaml` in the demo's folder and one line in the root `docker-compose.yml`. No manual setup is required: `docker compose up` starts everything. |
| **Same data on every start** | A demo with a database loads it in a one-off seed job. Only the seed job has the admin credentials, and the data is stored in `tmpfs`. |
| **Consistent HTTP API** | For a demo with an HTTP API: the `/api/v1` prefix, one error format (`ErrorOut`: a generic message plus an `error_id` that matches the log entry), documented status codes, and an OAuth 2.0 token response. |
| **Secure apart from the flaw** | The vulnerable part is limited to one place, an adapter or a config file. The rest follows the guidelines: secrets are required from the environment with no defaults in code, the audit log is protected against log injection, containers run as non-root with a read-only filesystem, and databases use least-privilege accounts on an internal network. The only exception is an attacker container that needs raw sockets; its stack runs on an internal network with no published port. |
| **Debug output is off by default** | Output that shows the executed SQL or the prompt sent to the model is disabled by default, because in a real application it would be an information disclosure. The one exception is `promptinj-demo`: its trace is on, because the model's wording proves nothing and the trace is what each step is judged by. |
| **Automated verification** | A demo with an HTTP API has a [Bruno](https://www.usebruno.com/) collection numbered `00`–`04`: stack check, login, the attack and the defense, and hardening. Each request has a description and an assertion. An attack that cannot be sent as an HTTP request, such as a network attack, has a `verify.sh` that runs it against both stacks and fails if the result is not the expected one. |
| **A write-up and a README** | An attack write-up in `docs/writeups/NN-name.md` based on [`docs/templates/writeup.md`](docs/templates/writeup.md), and a service README based on [`docs/templates/demo-readme.md`](docs/templates/demo-readme.md). |

---

## <img src="docs/assets/icons/sliders.svg" width="30" height="23" alt="">Technology

Packaging, verification and documentation are the same for every demo. The language, the
database and the libraries are chosen per demo.

<details>
<summary><b>The stack, in detail</b></summary>

| | |
| --- | --- |
| **Packaging** | Docker with Compose v2.20+ |
| **Verification** | a [Bruno](https://www.usebruno.com/) collection in `bruno/`, or `verify.sh` for a network attack; for a Python demo also [Ruff](https://docs.astral.sh/ruff/) and mypy, configured as in an existing `pyproject.toml` |
| **Documentation** | the templates in [`docs/`](docs/README.md), written in English |
| **Language** | Python 3.14 with [uv](https://docs.astral.sh/uv/) in the current demos; a new demo can use another language |
| **Database** | PostgreSQL 18, with [pgvector](https://github.com/pgvector/pgvector) where a demo needs embeddings; a new demo uses whatever its attack requires |
| **Libraries** | declared per demo in its own `pyproject.toml`, and listed in the demo's README |

</details>


The demos with an HTTP API use the same architecture: dependencies point inward only
(HTTP layer → use cases → domain), and concrete classes are selected in one place,
`container.py`. The vulnerable and the fixed variant implement the **same port**, so the
diff between them stays small.

---

## <img src="docs/assets/icons/file.svg" width="30" height="23" alt="">Documentation

| | |
| --- | --- |
| [`docs/`](docs/README.md) | attack write-ups, glossary, and an overview of the applied guidelines |
| [`docs/writeups/`](docs/writeups/) | the write-ups, one per demo |
| [Slides](https://nemanjaase.github.io/mithridates/) | the slides of each demo, as PDFs, to open in a browser or present |
| [`docs/templates/`](docs/templates/) | the templates for a new demo: [`writeup.md`](docs/templates/writeup.md) · [`demo-readme.md`](docs/templates/demo-readme.md) |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) | how to add a demo, and the code of conduct for contributors |
| [`LICENSE`](LICENSE) · [`CITATION.cff`](CITATION.cff) | the MIT license, and how to cite the lab in teaching or research |
| [`demos/sqli-demo/.env.example`](demos/sqli-demo/.env.example) · [`demos/promptinj-demo/.env.example`](demos/promptinj-demo/.env.example) | the settings you can change in each demo without editing code |

---

## <img src="docs/assets/icons/users.svg" width="30" height="23" alt="">Contributors

Everyone who has contributed to the lab; [`CONTRIBUTORS.md`](CONTRIBUTORS.md) lists them by
name. New to git? Make [your first pull request](CONTRIBUTING.md#your-first-pull-request)
the line with your name in that list. Then read [**CONTRIBUTING.md**](CONTRIBUTING.md) or
pick an issue labelled
[`help wanted`](https://github.com/nemanjaASE/mithridates/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22).

<a href="https://github.com/nemanjaASE/mithridates/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=nemanjaASE/mithridates" alt="The GitHub avatars of everyone who has contributed to Mithridates">
</a>

---

<p align="center">
  <sub>For teaching in an isolated local environment only. The vulnerable part is limited to
  one place per demo; the rest follows the <a href="docs/README.md#which-guidelines-are-applied">guidelines</a>.</sub>
</p>
