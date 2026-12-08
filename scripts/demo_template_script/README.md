# __NAME__

<p align="center">
  <img src="https://img.shields.io/badge/network-internal%20only-0a7ea4?style=flat-square" alt="internal network only">
  <img src="https://img.shields.io/badge/Python-3.14-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.14">
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker">
</p>

<p align="center">
  <b>⚠️ This code is deliberately vulnerable.</b> The whole stack runs on an internal Docker network, with no port published to the host. Keep it that way.
</p>

---

## <img src="../../docs/assets/icons/target.svg" width="30" height="23" alt="">What this service does

<!-- TODO(attack): what the system does and for whom, who the attacker is, where they sit on the network, and what they are after. Two or three sentences. -->

---

## <img src="../../docs/assets/icons/layers.svg" width="30" height="23" alt="">Technology

| | |
| --- | --- |
| **Language** | Python 3.14, managed with [uv](https://docs.astral.sh/uv/) |
| **Network** | one Docker network with `internal: true`: no port to the host, no route to the internet |
| **Attacker** | a Debian container with the attack's tools, in [`attacker/`](attacker/) |
| **Packaging** | Docker Compose. The target runs as an ordinary user, cannot write to its own disk and has no root privileges. The attacker container is not hardened: it keeps the capabilities the attack needs |
| **Verification** | [`verify.sh`](verify.sh), plus [Ruff](https://docs.astral.sh/ruff/) and mypy |

---

## <img src="../../docs/assets/icons/play.svg" width="30" height="23" alt="">Running it

You need Docker with Compose. The first build downloads the base images and takes a few
minutes.

```bash
cd demos/__NAME__
docker compose up --build --detach
docker compose exec __TOPIC__-attacker bash /attack/run-attack.sh
docker compose down
```

The fixed stack runs the same way, with `-f compose.safe.yaml` after `docker compose`.

---

## <img src="../../docs/assets/icons/zap.svg" width="30" height="23" alt="">The attack, step by step

<!-- TODO(attack): the steps, numbered, and what each one shows on the vulnerable stack and on the __safe__ one. -->

| # | Step | What happens on the vulnerable stack |
| --- | --- | --- |
| 1 | | |

---

## <img src="../../docs/assets/icons/network.svg" width="30" height="23" alt="">How it works

<!-- TODO(attack): the four figures below draw the generated placeholder. Redraw them for your attack, as step 6 of CONTRIBUTING.md shows, and rewrite the lead-in of each level. -->

**Level 1 — context.** Who runs the lab, and what it pulls from outside.

![The system, its user, and what it pulls from](docs/c1-context.svg)

**Level 2 — containers.** What runs on the internal network.

![The target and the attacker on one internal network](docs/c2-containers.svg)

**Level 3 — components.** What the attack passes through.

![What the attack passes through](docs/c3-components.svg)

**Level 4 — code.** The one place where the two stacks differ.

![One function, two settings](docs/c4-code.svg)

| | `vulnerable` | `__safe__` |
| --- | --- | --- |
| **Where** | `compose.yaml` | `compose.safe.yaml` |
| **The difference** | <!-- TODO(attack): what the vulnerable stack allows --> | <!-- TODO(attack): what the __safe__ stack does instead --> |

---

## <img src="../../docs/assets/icons/sliders.svg" width="30" height="23" alt="">Configuration

The two compose files set everything; there is no `.env`.

| Setting | `compose.yaml` | `compose.safe.yaml` | What it does |
| --- | --- | --- | --- |
| `VARIANT` | `vulnerable` | `__safe__` | <!-- TODO(attack): the setting that fixes the flaw --> |

---

## <img src="../../docs/assets/icons/shield.svg" width="30" height="23" alt="">Verification

[`verify.sh`](verify.sh) runs the same attack against both stacks, then removes them:

```bash
cd demos/__NAME__ && bash verify.sh
```

| Stack | It passes when |
| --- | --- |
| `compose.yaml` | <!-- TODO(attack): what proves the attack worked --> |
| `compose.safe.yaml` | <!-- TODO(attack): what proves the same attack failed --> |

It exits non-zero if either row does not hold. It runs locally, not in CI.

Static checks: `uv run ruff check .`

---

## <img src="../../docs/assets/icons/wrench.svg" width="30" height="23" alt="">Troubleshooting

| Symptom | Cause and what to do |
| --- | --- |
| `verify.sh` stops at `--wait` | A container did not become healthy. Run `docker compose logs` and read the first error. |
| `Cannot connect to the Docker daemon` | Docker is installed but not running. Start Docker Desktop. |

---

The full story of the attack: [`../../docs/writeups/__NN__-__SLUG__.md`](../../docs/writeups/__NN__-__SLUG__.md)
· Lab overview: [`../../README.md`](../../README.md)
