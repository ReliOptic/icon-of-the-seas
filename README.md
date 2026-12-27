# Icon of the Seas

A walk through eight places on board Icon of the Seas, in the browser and in real time: The Pearl, Central Park,
Surfside, a balcony stateroom, the AquaDome, Royal Bay, The Hideaway and Thrill Island. Everything is drawn in code
with open source tools.

An independent model from public photographs and deck plans, not affiliated with Royal Caribbean.

**On tiffin:** https://staging.tiffin.club/?p=pg_3j4v4o2a190i4t456j (page `pg_3j4v4o2a190i4t456j`)

## Run it

```sh
cd ship/app && npm ci && bash build.sh
npx serve pub
```

`ship/app/pub` holds the whole page, rooms included, so changing words, colors, sound or behavior needs nothing else.

| To change | Edit | Then |
|---|---|---|
| Words, sources and stops of a room | `ship/app/src/stops/<room>.json` | `build.sh` |
| Light, start point and people of a room | `ship/app/src/halls.js` | `build.sh` |
| Walking, camera, cards, buttons | `ship/app/src/app.js`, `walk.js`, `pub/app.css` | `build.sh` |
| How surfaces, water and glass are drawn | `ship/app/src/hall.js`, `scene.js` | `build.sh` |
| The shape or furniture of a room | `walk/pearl.py`, `shops.py`, `r_<room>.py` | `walk/bake.sh <room>` |
| The hull | `ship/src/ship.py`, `props.py` | `ship/ship.sh` |

A stop that moves also needs `walk/gn.py <room>` (The Pearl: `walk/nav.py`), which works out from where it can be seen.

## Rebuild the rooms

Linux, Python 3.13, Node 22, and the fonts Inter and Caladea (`apt install fonts-inter fonts-crosextra-caladea`).

```sh
python3.13 -m venv bl && bl/bin/pip install -r requirements.txt
(cd assets && python3 get.py $(cat models.txt))
(cd mats && python3 get.py $(cat materials.txt))
walk/bake.sh cabin
```

`bake.sh` finds the floor (`gn.py`), works out the light with Cycles (`gb.py`) and packs the room (`gp.py`) into
`ship/app/pub/hall`. A room takes 5 to 15 minutes on a CPU, and The Pearl about half an hour. For a quick look first:
`cd walk && ../bl/bin/python look.py cabin 800 32`.

The people are ready in `walk/people`. To make them again, put Microsoft Rocketbox in `people/rb` and run `people.py`,
then `packpeople.py`. Their paths come from `navs.py`, `route.py` and `who.py`.

## Look at it

From `ship/app`, with Playwright installed. Pictures land in `walk/out`.

```sh
node tour.mjs 390x844 a pearl      # every stop of a room
node touch.mjs                     # outside, a room, and back, by touch
node contrast.mjs                  # with walk/ct.py: can the names be read on the water
```

## Put it on tiffin

`bash ship/pack.sh` writes `ship/site.zip`. Send it with tiffin's connector: `start_page_upload` with kind `bundle`,
then `update_page` with the page id above. A page holds 30 MB, and this one is at 29.3, so something new needs room made for it.

## Next

- The first visit waits on shaders: 6.6 s to open and 7.1 s into The Pearl on a MacBook Air in Safari, then 0.4 s and 1.4 s
- People read as game characters: faces, cloth, movement
- The Pearl is pinker and flatter than the real one, and its tiles less crisp
- The carousel looks like plastic
- Speed and heat on a real iPhone are not measured

## Credits

See [THIRD_PARTY.md](THIRD_PARTY.md).
