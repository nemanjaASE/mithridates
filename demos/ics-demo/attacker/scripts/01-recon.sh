#!/usr/bin/env bash
# FAZA 1-2 — Reconnaissance and identification: find the broker on the segment.
source "$(dirname "$0")/lib.sh"

rule "FAZA 1 — where am I on the network"
ip -4 -o addr show "$IFACE" | awk '{print "  "$2": "$4}'

rule "FAZA 1 — who else is on the segment (nmap -sn)"
nmap -sn -n --max-retries 1 "$(subnet)" | grep -E "Nmap scan report|MAC Address" || true

BIP="$(broker_ip)"
rule "FAZA 2 — the MQTT broker is $BROKER_HOST = $BIP; fingerprint the service (nmap -sV)"
nmap -sV -Pn -n --max-retries 1 -p 1883,8883 "$BIP" | grep -E "PORT|open|mqtt|ssl|tcp" || true

rule "FAZA 3 — can we just subscribe? (no credentials yet)"
echo "  \$ mosquitto_sub -h $BIP -t '#'"
timeout 5 mosquitto_sub -h "$BIP" -p "$PORT" -t '#' -C 1 2>&1 | sed 's/^/  /' || true
echo "  -> the broker demands a username and password. Next: read them off the wire."
