#!/usr/bin/env bash
# The whole chain against the vulnerable broker: recon, sniff, inject.
source "$(dirname "$0")/lib.sh"
/recon/01-recon.sh
/recon/02-sniff.sh
/recon/03-open-the-valve.sh
rule "DONE — the plant obeyed a command nobody authorised."
