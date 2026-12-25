#!/bin/sh
# Backen, Fernmodelle richten, Handy-Datei abtrennen: art/bake.sh ktinf [skript argumente]
cd "$(dirname "$0")/.."; PY=${BPY:-python3}; n=$1; shift
$PY art/${1:-$n}.py ${2:-back} && $PY art/fixlod.py $n && $PY art/lodsplit.py keep $n && $PY art/pack.py $n ${n}_lod && echo "$n ganz fertig"
