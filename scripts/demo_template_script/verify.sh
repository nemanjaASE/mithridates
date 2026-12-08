#!/usr/bin/env bash
# Verification for __NAME__ (x-mithridates.verify: script). Runs the same attack against
# both stacks, and exits non-zero unless it works on compose.yaml and fails on
# compose.safe.yaml. CI does not run it; run it before a pull request:
#
#   cd demos/__NAME__ && bash verify.sh
#
# It needs Docker with Compose, builds both stacks, and removes them on exit.
set -euo pipefail
cd "$(dirname "$0")"

SAFE="compose.safe.yaml"
ATTACK=(exec -T __TOPIC__-attacker bash /attack/run-attack.sh)
fails=0

note() { printf '\n== %s\n' "$*"; }
pass() { printf '  PASS %s\n' "$*"; }
fail() { printf '  FAIL %s\n' "$*"; fails=$((fails + 1)); }

cleanup() {
  docker compose down -v --remove-orphans >/dev/null 2>&1 || true
  docker compose -f "$SAFE" down -v --remove-orphans >/dev/null 2>&1 || true
}
trap cleanup EXIT

# TODO(attack): what proves that the attack worked, and what proves that it failed. The
# placeholder reads the target's log: ACCEPTED for a command it ran, REFUSED for one it did not.

note "vulnerable stack: the attack should work"
docker compose up --detach --build --wait --wait-timeout 180
docker compose "${ATTACK[@]}" || true
if docker compose logs __TOPIC__-target 2>&1 | grep -q "ACCEPTED"; then
  pass "the target ran the attacker's command"
else
  fail "the target never ran the attacker's command"
fi
docker compose down -v --remove-orphans >/dev/null 2>&1 || true

note "__safe__ stack: the same attack should fail"
docker compose -f "$SAFE" up --detach --build --wait --wait-timeout 180
docker compose -f "$SAFE" "${ATTACK[@]}" || true
logs="$(docker compose -f "$SAFE" logs __TOPIC__-target 2>&1)"
if grep -q "REFUSED" <<<"$logs" && ! grep -q "ACCEPTED" <<<"$logs"; then
  pass "the target refused the attacker's command"
else
  fail "the target ran the attacker's command on the __safe__ stack"
fi

echo
if [ "$fails" -eq 0 ]; then
  echo "OK: the attack works on the vulnerable stack and fails on the __safe__ one."
  exit 0
fi
echo "FAILED: $fails check(s) did not hold."
exit 1
