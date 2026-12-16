#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
service=${1:-db}
client=${DOCKER_COMMAND:-docker}
if ! command -v "$client" >/dev/null 2>&1 && command -v docker.exe >/dev/null 2>&1; then
    client=docker.exe
fi
"$client" compose exec -T -- "$service" sh -c 'exec psql -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d "$POSTGRES_DB" -f /docker-entrypoint-initdb.d/init.sql'
