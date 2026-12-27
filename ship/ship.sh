#!/bin/bash
# the hull: drawn in Blender, squeezed for the web
cd "$(dirname "$0")/src" && ../../bl/bin/python export.py && cd ../app && node pack.mjs && gzip -9nc ../out/ship.glb > pub/ship.bin && cp ../out/props.json pub/
