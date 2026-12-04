#!/usr/bin/env bash
set -eu
cp -R "$(dirname "$0")/files/repo/." .
git init -q -b main
git -c user.email=eval@example.com -c user.name=eval add -A
git -c user.email=eval@example.com -c user.name=eval commit -q -m "account: deposits, withdrawals and fees"
