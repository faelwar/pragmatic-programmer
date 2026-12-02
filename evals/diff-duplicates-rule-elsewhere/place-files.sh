#!/usr/bin/env bash
set -eu
HERE="$(dirname "$0")"
cp -R "$HERE/files/repo/." .
git init -q -b main
git -c user.email=eval@example.com -c user.name=eval add -A
git -c user.email=eval@example.com -c user.name=eval commit -q -m "orders: create and find orders with CPF validation"
cp -R "$HERE/files/changes/." .
