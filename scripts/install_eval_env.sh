#!/usr/bin/env bash
# Install isolated policy and RoboTwin evaluation environments.
cd /root/EMIX || exit 1
bash dependencies/install_isolated.sh
result=$?
printf "%s\n" "$result" > /root/autodl-tmp/EMIX/job-logs/install-isolated.exit
printf "[finish] exit=%s utc=%s\n" "$result" "$(date -u +%FT%TZ)"
exit "$result"
