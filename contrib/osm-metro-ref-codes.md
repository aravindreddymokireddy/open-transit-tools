# OSM worklist: Hyderabad Metro station codes

68 of 69 Hyderabad Metro station nodes in OpenStreetMap carry **no code tag at
all**. A code lets a transit app line up an OSM node with a GTFS stop without
fuzzy name-matching (which breaks on exactly the spelling drift listed below).

**Read the licence note before tagging — this one is not as clean as the
entrances task.**

## Two different "codes" — don't conflate them

1. **Official signage code** → OSM `ref`.
   The code printed on the station's own signage / HMRL's official station
   list. OSM `ref` is for *this*. It is unverified whether HMRL publishes a
   per-station alphanumeric code; confirm on the ground or from an official
   HMRL source before adding `ref`. **Do not** invent one.

2. **GTFS `stop_id`** → a concordance tag (e.g. `gtfs:stop_id`), **not** `ref`.
   The metro GTFS feed uses the 3-letter ids in the table below as parent-
   station `stop_id`s. Useful to an app, but:
   - These look like feed-author abbreviations (`JR5`, `SEC_E`, `JBS`), not
     necessarily official codes — so they must not be dropped into `ref`.
   - They are **feed-derived**. Importing them into OSM is gated by the same
     unresolved licence (see `license-clarification.md`). Hold any bulk
     `gtfs:stop_id` tagging until that clears.

The table is published here as a **concordance for the app's own node↔feed
mapping** and as a candidate list to verify — station names are public facts
and the 3-letter abbreviations are below any copyright threshold. Coordinates
and all other feed fields are deliberately omitted.

## GTFS stop_id ↔ station (57 operational parent stations)

| stop_id | Station |
|---|---|
| AME | Ameerpet |
| ASM | Assembly |
| BEG | Begumpet |
| BLR | Balanagar |
| BTN | Bharat Nagar |
| CDP | Chikkadpally |
| CHP | Chaitanyapuri |
| DGC | Durgam Cheruvu |
| DSN | Dilsukh Nagar |
| ERA | Erragadda |
| ESI | ESI Hospital |
| GAB | Gandhi Bhavan |
| GNH | Gandhi Hospital |
| HSG | Habsiguda |
| HTC | HITEC City |
| IRM | Erra Manzil |
| JBS | JBS Parade Ground |
| JCP | Jubilee Hills Checkpost |
| JNT | JNTU College |
| JR5 | Road No 5 Jubilee Hills |
| KHA | Khairatabad |
| KPH | KPHB Colony |
| KUK | Kukatpally |
| LBN | L. B. Nagar |
| LKP | Lakdi-ka-pul |
| MAD | Madhapur |
| MET | Mettuguda |
| MGB | Mahatma Gandhi Bus Station |
| MKL | Malakpet |
| MSB | Musarambagh |
| MSH | Musheerabad |
| MSP | Moosapet |
| MUN | Madhura Nagar |
| MYP | Miyapur |
| NAG | Nagole |
| NAM | Nampally |
| NAR | Narayanaguda |
| NEM | New Market |
| NGR | NGRI |
| OMC | Osmania Medical College |
| PAR | Paradise |
| PED | Peddamma Gudi |
| PRG | Parade Ground |
| PRN | Prakash Nagar |
| PUN | Panjagutta |
| RDG | Raidurg |
| ROP | Rasoolpura |
| RTC | RTC Cross Roads |
| SCR | Secunderabad West |
| SEC_E | Secunderabad East |
| SRN | S. R. Nagar |
| STD | Stadium |
| SUB | Sultan Bazar |
| TAR | Tarnaka |
| UPL | Uppal |
| VOM | Victoria Memorial |
| YUG | Yusufguda |

## Name mismatches to watch when matching feed ↔ OSM

Fuzzy name-matching fails on these — resolve by hand:

- Feed **Erra Manzil** (`IRM`) ↔ OSM **Irrum Manzil**
- Feed **JBS Parade Ground** (`JBS`) vs **Parade Ground** (`PRG`) — two
  distinct Green/Blue-line stations, easy to swap.
- Feed **Secunderabad West** (`SCR`) and **Secunderabad East** (`SEC_E`) —
  code prefixes don't follow the names.
- OSM duplicate nodes (`Balanagar`/`Balanagar Metro`, `Kukatpally`/`Kukatpally
  Metro`, `Miyapur`/`miyapur metro`) — merge first (see
  `osm-metro-entrances.md`), else the concordance maps to a stray node.

## What to actually do

1. **App side (clean, now):** use the table as the node↔GTFS concordance in
   your own tooling; no OSM edit, no licence issue.
2. **OSM `ref` (needs signage):** when surveying entrances
   (`osm-metro-entrances.md`), read the official code off the signage and add
   `ref=` then. Same trip, no extra visit.
3. **OSM `gtfs:stop_id` concordance (needs licence):** hold until the TGSRTC /
   HMRL licence question resolves.
