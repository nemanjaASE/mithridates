#!/usr/bin/env bash
# Verification for ics-demo (x-mithridates.verify: script).
#
# This demo is a network attack, so a Bruno HTTP collection cannot express it. Instead this
# script is the proof: it runs the same attack against both stacks and exits non-zero unless
#
#   1. on the VULNERABLE stack the injected command reaches the plant (the valve opens), and
#   2. on the SAFE stack the sniff reads no password and the injected command is refused
#      (the valve stays shut).
#
# CI runs it from the demo folder; so can you:
#
#   cd demos/ics-demo && bash verify.sh
#
# It needs Docker with Compose, builds both stacks, and cleans them up on exit.
set -euo pipefail
cd "$(dirname "$0")"

SAFE="compose.safe.yaml"
fails=0

note()  { printf '\n\033[1;36m== %s\033[0m\n' "$*"; }
pass()  { printf '  \033[1;32mPASS\033[0m %s\n' "$*"; }
fail()  { printf '  \033[1;31mFAIL\033[0m %s\n' "$*"; fails=$((fails + 1)); }

cleanup() {
  docker compose down -v --remove-orphans >/dev/null 2>&1 || true
  docker compose -f "$SAFE" down -v --remove-orphans >/dev/null 2>&1 || true
}
trap cleanup EXIT

# --- 1. the vulnerable stack: the attack must succeed -------------------------------------
note "VULNERABLE stack: the attack should open the valve"
docker compose up -d --build --wait --wait-timeout 180
docker compose exec -T ics-attacker /recon/run-attack.sh || true

# The plant logs each command it is told to run; the injected one opens the inlet valve.
if docker compose logs ics-plant 2>&1 | grep -q "COMMAND RECEIVED inlet-valve -> open"; then
  pass "the plant obeyed the injected command (valve opened)"
else
  fail "the plant never logged the injected command — the attack did not land"
fi
docker compose down -v --remove-orphans >/dev/null 2>&1 || true

# --- 2. the safe stack: the same attack must get nowhere ----------------------------------
note "SAFE stack: TLS should hide the password and the ACL should refuse the command"
docker compose -f "$SAFE" up -d --build --wait --wait-timeout 180
out="$(docker compose -f "$SAFE" exec -T ics-attacker /recon/against-safe.sh 2>&1 || true)"
printf '%s\n' "$out"

if printf '%s' "$out" | grep -qE "readable MQTT passwords captured:[[:space:]]*0"; then
  pass "TLS hid the credentials — nothing readable on the wire"
else
  fail "the sniff read a password off the encrypted session"
fi

if printf '%s' "$out" | grep -qE "inlet_valve after:[[:space:]]*0"; then
  pass "the ACL refused the leaked credential — the valve stayed shut"
else
  fail "a leaked credential moved the valve on the safe stack"
fi

# --- verdict -----------------------------------------------------------------------------
echo
if [ "$fails" -eq 0 ]; then
  printf '\033[1;32mOK\033[0m — the attack works on the vulnerable stack and fails on the safe one.\n'
  exit 0
fi
printf '\033[1;31mFAILED\033[0m — %d check(s) did not hold.\n' "$fails"
exit 1
