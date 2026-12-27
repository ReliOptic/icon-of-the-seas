#!/bin/bash
# map then corners, then the room file: bakeall.sh ATLAS MAPSPP VTXSPP
cd "$(dirname "$0")"; P=../bl/bin/python; $P bakeroom.py map $1 $2 > out/map.log 2>&1 && $P bakeroom.py vtx $1 $3 > out/vtx.log 2>&1 && $P pack.py pearl > out/pack.log 2>&1; echo done $? >> out/pack.log
