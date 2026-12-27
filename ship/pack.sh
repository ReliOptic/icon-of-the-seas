#!/bin/bash
# the page as it goes up: only what it loads
cd "$(dirname "$0")"; bash app/build.sh; rm -rf dist site.zip; mkdir dist; cp -r app/pub/. dist/; rm -rf dist/dev.* dist/room dist/ship.glb dist/sea.png dist/leaf.png dist/still/cover.webp; du -sk dist/* | sort -n | tail -5; (cd dist && zip -qr ../site.zip .); ls -la site.zip; find dist -type f | xargs cat | wc -c
