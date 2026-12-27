#!/bin/bash
# lights a room and packs it for the page: bake.sh ROOM ...   (no name: every room)
# room, lightmap size, samples for the map, samples for the corners
cd "$(dirname "$0")"; P=../bl/bin/python; mkdir -p out
T="cabin 1024 32 24
aqua 2048 28 16
park 2048 18 14
surf 2048 16 14
hide 2048 20 14
bay 2048 12 12
thrill 2048 12 12"
for r in ${@:-pearl cabin aqua park surf hide bay thrill}; do
  if [ $r = pearl ]; then bash bakeall.sh 2048 24 14 && $P nav.py; continue; fi
  set -- $(grep "^$r " <<<"$T"); $P gn.py $r && $P gb.py $r both $2 $3 $4 && $P gp.py $r
done
