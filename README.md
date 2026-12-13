# open-transit-tools

Small, dependency-free Python scripts for cleaning and checking **GTFS** transit
feeds — written against Hyderabad's open feeds (TGSRTC bus, Hyderabad Metro, MMTS),
but the logic is generic GTFS.

Standard library only. No pip install. Python 3.9+.

## Why

Government GTFS exports are often technically valid but hard to use:

- **Over-split routes** — one `route_id` per stop pattern and direction, so a single
  bus number like `10H` shows up as 8 separate routes, every trip `direction_id=0`,
  no `trip_headsign`. A trip planner can't tell the two directions apart or label them.
- **No pre-computed interchanges** between bus, metro and suburban-rail feeds, which
  are published separately with their own stop IDs.

These scripts fix the first and build the second, without touching the underlying
timetable data (stops, stop_times, shapes are copied byte-for-byte).

## Scripts

| Script | Does | Usage |
|---|---|---|
| `regroup_gtfs.py` | Merge per-pattern routes into **one route per route number**; set `direction_id` from trip geometry; add `trip_headsign` from the last stop. Stops/stop_times/shapes unchanged. | `python3 regroup_gtfs.py official.zip merged.zip` |
| `build_transfers.py` | Find **walkable interchanges** (≤400 m straight line) across bus/metro/MMTS feeds → GTFS `transfers.txt`-style CSV, one row per direction, with distance. Metro entrances used as the walk target when present. | `python3 build_transfers.py bus.zip metro.zip mmts.zip transfers.csv` |
| `gtfs_check.py` | Quick **quality report**: missing optional files, bad/out-of-area coordinates, duplicate stop coords, routes with 0 trips, trips missing headsign/shape, stop_times without arrival_time, Telugu (non-ASCII) names. | `unzip feed.zip -d feed && python3 gtfs_check.py feed` |

Each non-trivial script carries inline `assert` self-checks that run on import, so a
broken edit fails loudly. Run any one directly to execute them.

## Try it on the sample

Synthetic sample feeds ship in `sample/` — **invented data, no real transit data** — shaped
like the real feeds (over-split bus routes, station/entrance metro rows, nearby MMTS stops),
so all three tools run straight after clone:

```sh
unzip sample/bus.zip -d /tmp/bus && python3 gtfs_check.py /tmp/bus
python3 regroup_gtfs.py sample/bus.zip /tmp/merged.zip
python3 build_transfers.py sample/bus.zip sample/metro.zip sample/mmts.zip /tmp/transfers.csv
```

Regenerate the sample any time with `python3 sample/make_sample.py`.

## Known limits (read before trusting output)

- `regroup_gtfs.py` direction test is a straight-line dot product on end stops; pure
  **loop routes** (first stop == last stop) all land in `direction_id=0`. Use shape
  geometry if loop direction matters.
- `build_transfers.py` distances are **straight-line** with flat station penalties, not
  surveyed door-to-platform walks. Route over OpenStreetMap footpaths for real accuracy.
- `gtfs_check.py` uses a crude lat/lon bounding box for "in Hyderabad", not a real boundary.

## Data and licensing — important

**This repository contains code only. It redistributes no transit data.**

Bring your own feed from the official source:

- **TGSRTC bus GTFS** — request at <https://www.tgsrtc.telangana.gov.in/open-data>
  (emailed link). Attribution required
  (`Contains data provided by Telangana State Road Transport Corporation (TGSRTC).`),
  no implied endorsement, and you must not modify it so it becomes inaccurate.
- **Hyderabad Metro GTFS** — <https://hmrl.co.in/open-data/>
- **MMTS GTFS** — <https://forms.gle/wyAsszAVSGyS7CE36> (feed is stale as of 2026-12)

**The TGSRTC bus licence is ambiguous — the publisher states two conflicting things:**

- The **Terms of Use** attached to the feed (via the form above) say the data is for
  *"non-commercial applications."*
- The **Telangana Open Data Portal** (`data.telangana.gov.in`) tags the *same* dataset as
  **GODL-India** (Government Open Data License – India), which *permits commercial use*
  with attribution.

Until the publisher reconciles this, treat the feed conservatively (attribution always;
non-commercial unless you have confirmation GODL-India governs). The **output** of
`regroup_gtfs.py` is a derivative and inherits whatever terms govern the input. Don't push
the merged feed into a commons consumed commercially (Mobility Database, OpenStreetMap)
until the licence is clarified. Running these tools on your own copy is fine either way.
See `contrib/license-clarification.md`.

## Open-transit commons — worklists

`contrib/` carries guides for improving Hyderabad's open transit data upstream
(not in this repo). The OSM worklists are **license-clean** (survey/imagery,
never feed-derived) and one station survey closes all three:

| File | What |
|---|---|
| `contrib/osm-metro-entrances.md` | Add missing metro entrance nodes — 66 of 69 stations have none. The biggest unblocked gap. |
| `contrib/osm-metro-platforms.md` | Map metro platforms (2 in all of OSM) + the `stop_area` wiring routers need. |
| `contrib/osm-metro-ref-codes.md` | 57-station GTFS `stop_id` concordance + how to add OSM `ref` from signage. |
| `contrib/osm-data-fixes.md` | Exact fixes: MMTS route-name typo + duplicate metro station nodes (with element ids). |
| `contrib/mdb-3361-license-fix.md` | The Mobility Database metadata fix (PR against MobilityData/mobility-database-catalogs). |
| `contrib/mdb-metro-mmts-fixes.md` | Fixes to the existing metro (mdb-2457) & MMTS (mdb-921) Mobility Database entries. |
| `contrib/license-clarification.md` | The TGSRTC non-commercial-vs-GODL-India licence question (see below). |

Bus route relations and registry entries are **parked on the licence
clarification** — don't import feed-derived geometry into OSM/Mobility Database
until it resolves.

## Licence

Code: **Apache-2.0** (see `LICENSE`). The transit data you feed in is governed by its
own provider's terms, not this licence.
