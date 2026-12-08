#!/usr/bin/env bash
# Shared helpers for the attack scripts.
set -euo pipefail

BROKER_HOST="${BROKER_HOST:-ics-broker}"
IFACE="${IFACE:-eth0}"
PORT="${PORT:-1883}"
OUT="/recon/output"
mkdir -p "$OUT"

broker_ip() { getent hosts "$BROKER_HOST" | awk '{print $1}' | head -n1; }
my_ip()     { ip -4 -o addr show "$IFACE" | awk '{print $4}' | cut -d/ -f1; }
# The local /24, so a sweep stays small (a Docker bridge is a /16 with a handful of hosts).
subnet()    { my_ip | awk -F. '{print $1"."$2"."$3".0/24"}'; }

rule() { printf '\n\033[1;36m== %s\033[0m\n' "$*"; }
