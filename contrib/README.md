# contrib — Hyderabad open-transit commons

Guides for improving Hyderabad's open transit data **upstream** — in
OpenStreetMap and the Mobility Database, not in this repo. The code lives one
level up; this folder is the contribution playbook.

## OpenStreetMap (license-clean — survey/imagery, never feed-derived)

One station survey closes the first three. Do the node merges in
`osm-data-fixes.md` **first**, so stop-area relations bind to one clean node.

| File | What | Size of gap |
|---|---|---|
| [`osm-metro-entrances.md`](osm-metro-entrances.md) | Add metro entrance nodes (`railway=subway_entrance`). | 66 of 69 stations have none — biggest unblocked gap |
| [`osm-metro-platforms.md`](osm-metro-platforms.md) | Map platforms + the `stop_area` wiring routers need. | 2 platforms in all of OSM |
| [`osm-metro-ref-codes.md`](osm-metro-ref-codes.md) | Add `ref` from signage; 57-station GTFS `stop_id` concordance. | 68 of 69 stations untagged |
| [`osm-data-fixes.md`](osm-data-fixes.md) | MMTS route-name typo + duplicate metro station nodes (exact element ids). | 1 typo, 3 dupe pairs |

## Mobility Database

| File | What |
|---|---|
| [`mdb-3361-license-fix.md`](mdb-3361-license-fix.md) | One-line metadata fix to source mdb-3361 (wrong licence URL). PR against `MobilityData/mobility-database-catalogs`. |
| [`mdb-metro-mmts-fixes.md`](mdb-metro-mmts-fixes.md) | Fixes to the existing metro (mdb-2457) & MMTS (mdb-921) entries: wrong state (Andhra Pradesh→Telangana), null bbox, bad licence URLs, wrong redirect. Clean-now vs gated split. |

## Licence question (blocks the rest)

| File | What |
|---|---|
| [`license-clarification.md`](license-clarification.md) | The TGSRTC non-commercial-vs-GODL-India contradiction, and the note asking the Open Data Unit to reconcile it. |

**Parked until the licence clears:** importing feed-derived geometry into OSM
(bus route relations — 643 stops but 3 routes mapped) or the Mobility Database /
Transitland registry. Don't push feed-derived data into a commons consumed
commercially until then. Everything in the OSM section above is unblocked
regardless, because none of it comes from the feed.
