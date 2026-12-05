#!/bin/sh
set -eu
film=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cli="$film/../../node_modules/.bin/hyperframes"
if [ ! -x "$cli" ]; then
  cli="$film/../node_modules/.bin/hyperframes"
fi
if [ ! -x "$cli" ]; then
  echo 'Brak HyperFrames. Uruchom npm install w korzeniu repozytorium.' >&2
  exit 1
fi
exec "$cli" "$@"
