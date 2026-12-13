# OSM worklist: Hyderabad Metro station entrances

Hyderabad Metro stations are mapped as points in OpenStreetMap, but their
**entrances** are almost entirely missing. Entrance nodes are what routers need
to send a pedestrian to the right staircase instead of the centre of the
platform box. This is the highest-value, lowest-friction open-transit
contribution for Hyderabad right now.

Everything here is **license-clean**: entrances are mapped from aerial imagery,
Mapillary street-level, and ground survey — **not** from any GTFS feed. Do not
trace or import entrance positions from the TGSRTC/metro GTFS feed; its licence
is unresolved (see `license-clarification.md`), and OSM requires a provably
compatible source.

## Gap (live Overpass scan, Hyderabad bbox 17.2–17.65 / 78.2–78.75)

| Layer | OSM state |
|---|---|
| Metro station points | ~69 nodes (>= 57 operational) — covered |
| Metro lines (`route=subway`) | 6 relations (3 lines x 2 dir) — covered |
| **Metro entrances (`railway=subway_entrance`)** | **7 nodes total; only 3 stations have one within 250 m** |
| **Metro platforms (`public_transport=platform`+`subway=yes`)** | **2, both unnamed** |
| **Metro station `ref` codes** | **1 of 69 nodes tagged** |

Only **Paradise, Rasoolpura, Uppal** currently have entrance nodes.

Reproduce the scan:

```
curl -s --compressed -A "open-transit-tools/1.0" \
  --data-urlencode 'data=[out:json][timeout:120];
    (node["station"="subway"](17.2,78.2,17.65,78.75);
     node["railway"="station"]["subway"="yes"](17.2,78.2,17.65,78.75);)->.st;
    node["railway"="subway_entrance"](17.2,78.2,17.65,78.75)->.en;
    .st out body; .en out body;' \
  https://overpass-api.de/api/interpreter
```

## How to map one entrance

Add a **node** at each physical staircase/lift mouth on the street, tagged:

```
railway = subway_entrance
```

Optional but useful:

```
ref        = A            # the letter/number on the station signage, if any
name       = Ameerpet Entry/Exit A
wheelchair = yes | limited | no     # lift present?
```

Notes:
- One node **per physical entrance**, not one per station. Most stations have
  2–4 (often one each side of the road, plus skywalk mouths).
- Place the node where a pedestrian actually enters from the footpath, not on
  the concourse.
- If the station point itself lacks a `ref` (station code), add it from
  official signage while you are there — 68 of 69 are missing it.
- GTFS equivalent: these become `location_type=2` rows in `stops.txt` with
  `parent_station` pointing at the station — exactly the layer the tooling's
  sample feed fakes.

## Checklist — operational stations missing entrances

Under-construction (Phase 2B, old city) excluded; map once built.

### Red Line (LB Nagar ↔ Miyapur)
- [ ] LB Nagar
- [ ] Victoria Memorial
- [ ] Chaitanyapuri
- [ ] Dilsukh Nagar
- [ ] Musarambagh
- [ ] New Market
- [ ] Malakpet
- [ ] MG Bus Station (Red)
- [ ] Osmania Medical College
- [ ] Gandhi Bhavan
- [ ] Assembly
- [ ] Nampally
- [ ] Khairatabad
- [ ] Lakdi-ka-pul
- [ ] Irrum Manzil
- [ ] Panjagutta
- [ ] Ameerpet (Red)
- [ ] S.R. Nagar
- [ ] ESI Hospital
- [ ] Erragadda
- [ ] Moosapet
- [ ] Bharat Nagar
- [ ] Balanagar
- [ ] Kukatpally
- [ ] KPHB Colony
- [ ] JNTU College
- [ ] Miyapur

### Blue Line (Nagole ↔ Raidurg)
- [ ] Nagole
- [ ] Habsiguda
- [ ] NGRI
- [ ] Tarnaka
- [ ] Mettuguda
- [ ] Secunderabad East
- [ ] Parade Grounds (Blue)
- [ ] Prakash Nagar
- [ ] Begumpet
- [ ] Ameerpet (Blue)
- [ ] Madhura Nagar
- [ ] Yusufguda
- [ ] Road No 5 Jubilee Hills
- [ ] Jubilee Hills Checkpost
- [ ] Peddamma Gudi
- [ ] Madhapur
- [ ] Durgam Cheruvu
- [ ] HITEC City
- [ ] Raidurg

### Green Line (JBS Parade Grounds ↔ MG Bus Station)
- [ ] JBS
- [ ] Parade Grounds (Green)
- [ ] Secunderabad West
- [ ] Gandhi Hospital
- [ ] Musheerabad
- [ ] RTC Cross Roads
- [ ] Chikkadpally
- [ ] Narayanaguda
- [ ] Sultan Bazar
- [ ] Stadium
- [ ] MG Bus Station (Green)

Already done: Paradise, Rasoolpura, Uppal.

## Side cleanup: duplicate / mis-tagged station nodes

The scan found the same station mapped twice under drifting names. Merge or
retag these (keep the clean name, delete the stray):

- `Balanagar` + `Balanagar Metro`
- `Kukatpally` + `Kukatpally Metro`
- `Miyapur` + `miyapur metro`
- `L. B. Nagar Metro Station` — normalise to the line's naming

## Why this and not bus routes

Hyderabad has 643 bus stops in OSM but only 3 `route=bus` relations. Building
those routes *from* GTFS #3361 would be higher volume — but it is **blocked**
on the same licence question as the registry work. Entrances need no feed, so
they are unblocked today.
