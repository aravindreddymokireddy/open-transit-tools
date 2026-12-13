# OSM worklist: Hyderabad Metro platforms

Hyderabad Metro platforms are effectively **unmapped** in OpenStreetMap — the
live scan found **2 platform objects total, both unnamed**, for 57 operational
stations. Platforms are what a router snaps a boarding point to and what tells a
rider which side of the island/pair their train leaves from.

License-clean, same as entrances: map platforms from aerial imagery + survey,
**not** from the GTFS feed. Platform *numbers* (1/2) are public facts off the
signage; do not import geometry or ids from the feed (licence unresolved — see
`license-clarification.md`).

## Scan

```
curl -s --compressed -A "open-transit-tools/1.0" \
  --data-urlencode 'data=[out:json][timeout:120];
    (node["public_transport"="platform"]["subway"="yes"](17.2,78.2,17.65,78.75);
     way ["public_transport"="platform"]["subway"="yes"](17.2,78.2,17.65,78.75);)out tags;' \
  https://overpass-api.de/api/interpreter
```

## How to map a platform

Draw a **way** (closed area preferred, or a line) along each platform edge,
tagged:

```
public_transport = platform
subway           = yes
```

Useful extras:

```
ref      = 1            # the platform number on signage
name     = Platform 1
level    = 2            # elevated metro — most are +1/+2/+3; set the real level
wheelchair = yes
```

Then wire it up so routing works:

- Add a `public_transport=stop_position` node (tagged `subway=yes`) on the rail
  way at each platform, and
- Put platform + stop_position into the station's `public_transport=stop_area`
  relation (create one per station if absent: `type=public_transport`,
  `public_transport=stop_area`, members = station node, platforms,
  stop_positions, entrances).

GTFS equivalent: each platform is a `location_type=0` child stop with
`parent_station` set — the feed already models two per station
(`MYP1`/`MYP2` under `MYP`). Confirm the physical count on the ground; it is
the authority, not the feed.

## Platform count rule of thumb

- **Standard station:** 2 side platforms (one per direction). Default assume 2.
- **Interchange (two levels / two station boxes):** map each line's pair
  separately and keep them in distinct `stop_area` relations. Hyderabad
  interchanges:
  - **Ameerpet** — Red ↔ Blue
  - **Mahatma Gandhi Bus Station (MGBS)** — Red ↔ Green
  - **Parade Ground / JBS** — Blue ↔ Green
- **Terminals** (LB Nagar, Miyapur, Raidurg, Nagole, JBS, MGBS): may have an
  extra turnback/island — check imagery.

## Checklist (57 operational stations · default 2 platforms each)

### Red Line (LB Nagar ↔ Miyapur)
- [ ] LB Nagar (terminal)
- [ ] Victoria Memorial
- [ ] Chaitanyapuri
- [ ] Dilsukh Nagar
- [ ] Musarambagh
- [ ] New Market
- [ ] Malakpet
- [ ] MGBS *(interchange: Red↔Green)*
- [ ] Osmania Medical College
- [ ] Gandhi Bhavan
- [ ] Assembly
- [ ] Nampally
- [ ] Khairatabad
- [ ] Lakdi-ka-pul
- [ ] Irrum Manzil
- [ ] Panjagutta
- [ ] Ameerpet *(interchange: Red↔Blue)*
- [ ] S.R. Nagar
- [ ] ESI Hospital
- [ ] Erragadda
- [ ] Moosapet
- [ ] Bharat Nagar
- [ ] Balanagar
- [ ] Kukatpally
- [ ] KPHB Colony
- [ ] JNTU College
- [ ] Miyapur (terminal)

### Blue Line (Nagole ↔ Raidurg)
- [ ] Nagole (terminal)
- [ ] Uppal
- [ ] Habsiguda
- [ ] NGRI
- [ ] Tarnaka
- [ ] Mettuguda
- [ ] Secunderabad East
- [ ] Parade Ground *(interchange: Blue↔Green)*
- [ ] Paradise
- [ ] Rasoolpura
- [ ] Prakash Nagar
- [ ] Begumpet
- [ ] Ameerpet *(interchange — see Red)*
- [ ] Madhura Nagar
- [ ] Yusufguda
- [ ] Road No 5 Jubilee Hills
- [ ] Jubilee Hills Checkpost
- [ ] Peddamma Gudi
- [ ] Madhapur
- [ ] Durgam Cheruvu
- [ ] HITEC City
- [ ] Raidurg (terminal)

### Green Line (JBS Parade Ground ↔ MGBS)
- [ ] JBS (terminal, interchange with Parade Ground)
- [ ] Secunderabad West
- [ ] Gandhi Hospital
- [ ] Musheerabad
- [ ] RTC Cross Roads
- [ ] Chikkadpally
- [ ] Narayanaguda
- [ ] Sultan Bazar
- [ ] Stadium
- [ ] MGBS (terminal, interchange — see Red)

## Do it with the entrances pass

Platforms, entrances (`osm-metro-entrances.md`) and `ref` codes
(`osm-metro-ref-codes.md`) are all the same survey. One imagery/Mapillary pass
per station closes all three. Merge the duplicate station nodes first so the
`stop_area` relations attach to one clean node.
