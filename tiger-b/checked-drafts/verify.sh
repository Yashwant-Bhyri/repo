#!/bin/sh
set -eu
cd "$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)"
sha256sum -c SHA256SUMS
(cd corroboration && python3 -B -m unittest -q && python3 -B stress.py | cmp - results.json)
(cd composer && python3 -B -m unittest -q && python3 -B benchmark.py | cmp - results.json)
(cd decoder && python3 -B -m unittest -q)
