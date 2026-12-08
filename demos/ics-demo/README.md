# ics-demo

<p align="center">
  <img src="https://img.shields.io/badge/transport-MQTT-660066?style=flat-square" alt="MQTT">
  <img src="https://img.shields.io/badge/Python-3.14-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.14">
  <img src="https://img.shields.io/badge/Mosquitto-2.0-3C5280?style=flat-square&logo=eclipsemosquitto&logoColor=white" alt="Eclipse Mosquitto 2.0">
  <img src="https://img.shields.io/badge/Kali-Linux-557C94?style=flat-square&logo=kalilinux&logoColor=white" alt="Kali Linux">
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker">
</p>

<p align="center">
  <b>⚠️ Deliberately vulnerable, for a local lab only.</b>
  Nothing is published to the host; the whole stack runs on an internal Docker network.
</p>

---

## What this service does

A small MQTT water-filtration plant: a broker, a digital twin of the plant, and an operator
console that drives it. Every client authenticates with a username and a password.

The attacker is a fourth host on the same network: a compromised machine or a rogue device.
It reads the unencrypted MQTT traffic, takes the broker password out of a packet, and sends a
command that opens a valve. The control path is protected only by that password; the password
travels in clear text, and the broker lets any authenticated account publish any command.

---

## Technology

| | |
| --- | --- |
| **Transport** | MQTT over TCP: plain on `1883`, TLS 1.3 on `8883` |
| **Broker** | Eclipse Mosquitto 2.0, with a password file and (on the safe stack) a per-client ACL |
| **Services** | Python 3.14, managed with [uv](https://docs.astral.sh/uv/); the plant (digital twin) and the SCADA console, both [paho-mqtt](https://pypi.org/project/paho-mqtt/) clients |
| **Attacker** | Kali Linux with `nmap`, `tshark`, `arpspoof` and `mosquitto-clients` |
| **Packaging** | Docker Compose, on an `internal` network with no port published to the host |
| **Verification** | [`verify.sh`](verify.sh) (a network attack, so not a Bruno collection), plus [Ruff](https://docs.astral.sh/ruff/) and mypy |

---

## Running it

You need Docker with Compose.

```bash
cd demos/ics-demo
docker compose up -d --build
```

There is no web page to open. Watch the plant in one terminal:

```bash
docker compose logs -f ics-plant
```

In another, run the attacker's chain (recon, sniff, inject) in one go:

```bash
docker compose exec ics-attacker /recon/run-attack.sh
```

You will see the sniffed `scada_user` credential in clear text, the full topic tree dumped
with it, and then, in the `ics-plant` log, `COMMAND RECEIVED inlet-valve -> open`. The
attacker needed no credentials, only a position on the network.

```bash
docker compose down -v
```

---

## The attack, step by step

The whole chain is `docker compose exec ics-attacker /recon/run-attack.sh`, or run each phase
on its own:

| # | Phase | Script | What happens |
| --- | --- | --- | --- |
| 1 | Recon | `01-recon.sh` | `ip addr`, then `nmap -sn` sweeps the segment and finds the broker |
| 2 | Identify | `01-recon.sh` | `nmap -sV` on the broker shows MQTT open on `1883`; a blind subscribe is refused without a password |
| 3 | Sniff | `02-sniff.sh` | `arpspoof` puts the attacker between the broker and its clients; `tshark` captures the CONNECT packet; the password is read out of it in clear text |
| 4 | Enumerate | `03-open-the-valve.sh` | with the stolen credential, `mosquitto_sub -t '#'` dumps every topic |
| 5 | Inject | `03-open-the-valve.sh` | `mosquitto_pub` to a command topic opens the valve and stops a pump |

On the **safe** stack the same chain gets nowhere: the capture yields only the TLS handshake,
and a command sent with a leaked credential is refused.

```bash
docker compose -f compose.safe.yaml up -d --build
docker compose -f compose.safe.yaml exec ics-attacker /recon/against-safe.sh
```

---

## How it works

The demo at the four levels of the **C4 model**, drawn from the code with
[`docs/diagrams.py`](docs/diagrams.py) in the repository's house style.

**Level 1 — context.** The lab as one box, the attacker who sits on its network, and the
public registries it pulls from.

![The lab, the attacker, and what it pulls in](docs/c1-context.svg)

**Level 2 — containers.** Four containers on one internal network, the attacker among them.

![Four containers on one internal network](docs/c2-containers.svg)

| Container | What it is | Role |
| --- | --- | --- |
| `ics-broker` | Eclipse Mosquitto | the MQTT broker; requires a username and password |
| `ics-plant` | the digital twin | subscribes to commands, publishes the plant's state |
| `ics-scada` | a stand-in SCADA console | logs in now and then and issues routine commands |
| `ics-attacker` | Kali Linux | the intruder: `nmap`, `tshark`, `arpspoof`, `mosquitto_pub` |

The broker, the plant and the console are the system; the attacker is the fourth container.
Unlike the web demos it is **not hardened**: sniffing and ARP spoofing need raw-socket
capabilities (`NET_ADMIN`, `NET_RAW`), which a locked-down container cannot have. What
contains it instead is the network: it is `internal`, and nothing is published to the host.

**Level 3 — components.** The three scripts in the attacker's box, run in order: recon, sniff,
inject.

![The attacker's scripts, run in order](docs/c3-components.svg)

**Level 4 — code.** The one difference between the two stacks: the listener the broker opens,
and the checks it loads.

![The broker's two configs](docs/c4-code.svg)

| | vulnerable | safe |
| --- | --- | --- |
| **Listener** | plain MQTT on `1883` | TLS 1.3 on `8883` |
| **On the wire** | the CONNECT password is clear text | the whole session is encrypted |
| **Authorization** | none: any account may publish anywhere | a per-client ACL (least privilege) |
| **Injected command** | opens the valve | refused by the broker |

---

## Configuration

The compose files set the lab values directly; there is no `.env` for this demo. The
services read these variables:

| Variable | Default (safe stack) | What it does |
| --- | --- | --- |
| `MQTT_BROKER` | `ics-broker` | the broker's hostname |
| `MQTT_PORT` | `1883` / `8883` | plain on the vulnerable stack, TLS on the safe one |
| `MQTT_TLS` | `1` (safe only) | turns on TLS in the client |
| `MQTT_CA_CERT` | `/certs/ca.crt` | the CA the client checks the broker against |
| `MQTT_USERNAME` / `MQTT_PASSWORD` | per service | the account the service logs in with |
| `PUBLISH_INTERVAL` | `2.0` | seconds between the plant's state updates |

### Accounts

The credentials are fictional lab values, printed here on purpose: the whole lesson is that
they can be read off the wire anyway.

| Account | Password | Job |
| --- | --- | --- |
| `scada_user` | `secure_scada_2024!` | the console: sends commands |
| `simulator_user` | `secure_sim_2024!` | the plant: publishes state |
| `admin_user` | `secure_admin_2024!` | broker management |

---

## Verification

A network attack cannot be expressed as an HTTP request, so this demo is verified by
[`verify.sh`](verify.sh) rather than a Bruno collection. It builds both stacks and proves:

| On the stack | What it checks |
| --- | --- |
| `compose.yaml` (vulnerable) | the attack lands: the plant logs `COMMAND RECEIVED inlet-valve -> open` |
| `compose.safe.yaml` (safe) | the sniff reads **0** passwords (TLS), and the leaked credential leaves the valve shut (ACL) |

```bash
cd demos/ics-demo && bash verify.sh
```

It exits non-zero if either row above does not hold.

Static checks: `uv run ruff check .`

---

## Troubleshooting

| Symptom | Cause and what to do |
| --- | --- |
| `02-sniff.sh` captures no credentials | The console only reconnects every few seconds; let the capture run longer with `SECONDS_CAP=24 /recon/02-sniff.sh`. |
| `03-open-the-valve.sh` says "No sniffed credentials" | Run `02-sniff.sh` first, or pass a username and password as arguments. |
| `against-safe.sh` still shows a password | The safe broker was not rebuilt: `docker compose -f compose.safe.yaml up -d --build`. |
| `Cannot connect to the Docker daemon` | Docker is installed but not running: start Docker Desktop. |

---

The full write-up: [`../../docs/writeups/03-unencrypted-mqtt.md`](../../docs/writeups/03-unencrypted-mqtt.md)
· Slides to present it: [`docs/slides/unencrypted-mqtt.pdf`](docs/slides/unencrypted-mqtt.pdf)
· Lab overview: [`../../README.md`](../../README.md)
