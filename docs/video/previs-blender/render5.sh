#!/bin/bash
cd "$(dirname "$0")"
mkdir -p out
for s in exterior_night exterior_dawn hallway nurse itdesk team; do
  start=$(date +%s)
  blender -b --python real.py -- $s out/$s.png 128 > out/$s.log 2>&1
  echo "$s $(( $(date +%s) - start ))s" >> out/times.txt
done
echo ALLDONE >> out/times.txt
