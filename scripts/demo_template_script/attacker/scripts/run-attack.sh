#!/usr/bin/env bash
# The attack, run inside the attacker container:
#
#   docker compose exec __TOPIC__-attacker bash /attack/run-attack.sh
#
# TODO(attack): replace this placeholder with the attack. It only sends one command to the
# target and prints the answer: `accepted` on the vulnerable stack, `refused` on the
# __safe__ one.
set -euo pipefail

TARGET="__TOPIC__-target"
echo "sending a command to $TARGET:9000"
printf 'unlock\n' | nc -w 3 "$TARGET" 9000
