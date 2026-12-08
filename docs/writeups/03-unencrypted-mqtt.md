# 03 — Sniffing an unencrypted SCADA network

| | |
| --- | --- |
| **OWASP Top 10** | [A04:2025 – Cryptographic Failures](https://top10.owasp.org/2025/A04_2025-Cryptographic_Failures/) (A02 in the 2021 edition): the credentials cross the wire in clear text. Behind it, [A01:2025 – Broken Access Control](https://top10.owasp.org/2025/A01_2025-Broken_Access_Control/) (A01 in the 2021 edition too): the broker has no ACL |
| **CWE** | [CWE-319: Cleartext Transmission of Sensitive Information](https://cwe.mitre.org/data/definitions/319.html); also [CWE-862: Missing Authorization](https://cwe.mitre.org/data/definitions/862.html) on the broker |
| **CIA** | **Confidentiality**: the broker password and all telemetry are read from captured packets. **Integrity**: the attacker injects commands that change physical actuators. **Availability**: stopping pumps or filters halts water treatment |

> This is a `verify: script` demo. The attack is a packet capture and a command injection,
> not an HTTP request, so it has no Bruno collection; `verify.sh` runs the attack against both
> stacks and is run locally rather than in CI. The attacker container is left unhardened on
> purpose, because sniffing and ARP spoofing need the raw-socket capabilities a hardened
> container drops.

## The attack

The plant is driven over MQTT. A Mosquitto broker sits between the plant's digital twin and a
SCADA console: the console publishes commands, the plant acts on them, and the plant publishes
its state back. The broker is not open; every client must authenticate with a username and a
password. That password is the only control on the command path, and on its own it is not
enough, for two reasons that combine.

The attacker starts as a host on the plant's network with no credentials, and works through
five phases (`attacker/scripts/` in the demo):

1. **Reconnaissance.** `ip addr` and `nmap -sn` across the segment locate the broker.
2. **Identification.** `nmap -sV` on the broker shows MQTT open on port 1883. A
   subscription with no credentials (`mosquitto_sub -t '#'`) is refused with *Connection
   Refused: not authorised*, so the broker requires a password.
3. **Sniffing.** The attacker uses ARP spoofing to place itself between the broker and its
   clients, then captures the traffic with `tshark`. MQTT on port 1883 is plain TCP, and the
   CONNECT packet carries the username and password as clear-text strings. The console's
   credentials (`scada_user` / `secure_scada_2024!`) are read straight from the capture, along
   with the commands already crossing the broker.
4. **Enumeration.** With the stolen credentials, `mosquitto_sub -t '#'` returns the whole topic
   tree: every component, every state and every command topic.
5. **Injection.** `mosquitto_pub` to `ibis/water_filtration/commands/valve/inlet` with payload
   `1` opens the inlet valve; a second command stops a feed pump. The plant applies both, and
   its telemetry shows the water level rising and the purity falling.

## Why it works

Two weaknesses combine:

- **The MQTT session is unencrypted.** Port 1883 is plain TCP. MQTT places the username and
  password in the CONNECT packet as length-prefixed strings, with no transport protection, so
  anyone who can observe the traffic can read them. On a switched network the attacker must
  first be on the path between a client and the broker, which is the purpose of the ARP
  spoofing. Once on the path, nothing further protects the credentials.
- **The broker enforces no authorization.** Authentication is not authorization. Any client
  holding a valid credential may publish to any topic, command topics included. A credential
  meant only to read a dashboard is enough to issue commands to the plant.

## The fix

The safe stack (`compose.safe.yaml`) adds the two missing controls, and the same attack
(`attacker/scripts/against-safe.sh`) gets nowhere:

- **TLS on port 8883.** The whole session, including the CONNECT password, is encrypted. The
  capture now contains only the TLS handshake, with no readable username or password. This
  removes the secret from the wire and is the direct fix for the sniffing.
- **A per-client ACL** (`broker/acl`). Each account is restricted to the topics its role
  needs: the simulator may publish state and read commands, the console may publish commands
  and read state, and neither may do the other's work. A credential stolen by some other means
  can then do only its own job; a leaked `simulator_user` cannot send a command, and the broker
  drops the attempt.

TLS closes this attack. The ACL is defense in depth behind it, so that a credential
compromised through phishing or reuse still cannot drive the plant. Both controls are enforced
by the broker, from the TLS session and the authenticated username, not from anything the
client asserts about itself.

## What this demo does not cover

- **How the attacker reaches the path.** The demo uses ARP spoofing on the Docker network so
  the capture is reliable. Preventing that (switch port security, network segmentation, 802.1X)
  is a separate control. The point here is that once an attacker is on the path, clear-text
  credentials expose everything.
- **The public bridge.** A real plant broker often bridges its command topics from a public
  broker such as `broker.hivemq.com`, which could let an unauthenticated internet client publish
  the very commands this attack injects. The demo keeps everything on an internal network and
  does not reproduce that egress; it is a related problem that deserves its own write-up.
- **Certificate management.** The lab uses a throwaway CA and a long-lived server certificate.
  A real deployment needs client certificates, rotation and revocation.
- **Spoofed telemetry.** The plant is trusted to report its own state. An attacker who could
  publish false readings could mislead the operator, which is a separate integrity problem.

## References

- OWASP — [A04:2025 Cryptographic Failures](https://top10.owasp.org/2025/A04_2025-Cryptographic_Failures/) · [A01:2025 Broken Access Control](https://top10.owasp.org/2025/A01_2025-Broken_Access_Control/) · [Transport Layer Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html)
- MITRE — [CWE-319: Cleartext Transmission of Sensitive Information](https://cwe.mitre.org/data/definitions/319.html) · [CWE-862: Missing Authorization](https://cwe.mitre.org/data/definitions/862.html)
- MITRE ATT&CK for ICS — [T0842: Network Sniffing](https://attack.mitre.org/techniques/T0842/) · [T0855: Unauthorized Command Message](https://attack.mitre.org/techniques/T0855/) · [T0830: Adversary-in-the-Middle](https://attack.mitre.org/techniques/T0830/)
