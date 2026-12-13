"""Merge the TGSRTC GTFS feed's per-pattern routes into one route per route number.

The official feed (Sept 2026 format) has one route_id per stop pattern and per
direction: "10H" appears 8 times, every trip is direction 0, no trip has a
headsign. This merges route_ids that share a route number, sets direction_id,
and adds trip_headsign. Stops, stop_times and shapes are copied byte for byte.

usage: python3 regroup_gtfs.py official.zip merged.zip
"""
import collections, csv, io, re, sys, zipfile

PART = r"\d+[A-Z]{0,3}"  # 10, 10H, 107VR, 203AK
PATTERNS = [
    re.compile(rf"^\s*({PART}(?:\s*/\s*(?:{PART}|[A-Z]{{1,2}}))*)(?=[-_ (]|$)", re.I),
    re.compile(r"^\s*(A[A-Z])(?=\s*-?\s*\(|$)", re.I),  # airport liners: AL, AJ, AC
]


def route_number(text):
    """Route number at the start of text, or None."""
    for p in PATTERNS:
        m = p.match(text)
        if m:
            return re.sub(r"\s", "", m.group(1)).upper()
    return None


def headsign(stop_name):
    """'Kondapur  Twd Koti' -> 'Kondapur': the 'Twd' part tells stop pairs apart, it is not a destination."""
    return re.sub(r"\s+", " ", re.split(r"\s+twd\s+", stop_name, flags=re.I)[0]).strip()


assert route_number("217C_LINGAMPALLY_CBS") == "217C"
assert route_number("90B/U_BANDLAGUDA_BUS_DEPOT_UPPAL_X_ROAD") == "90B/U"
assert route_number("218C/I_ISNAPUR_KACHIGUDA_DEPOT") == "218C/I"
assert route_number("AL") == "AL" and route_number("AC (JBS - RGIA)") == "AC"
assert route_number("218 I") == "218"            # differs from the full name, so the caller treats it as malformed
assert route_number("1QoPrVFJ") is None and route_number("_GITAM_UNIVERSITY") is None
assert headsign("Kondapur  Twd Koti") == "Kondapur" and headsign("Charminar") == "Charminar"


def main(src, dst):
    zin = zipfile.ZipFile(src)
    rows = lambda n: csv.DictReader(io.TextIOWrapper(zin.open(n), encoding="utf-8-sig", newline=""))
    stops = {s["stop_id"]: (s["stop_name"], float(s["stop_lat"]), float(s["stop_lon"])) for s in rows("stops.txt")}
    routes, trips = list(rows("routes.txt")), list(rows("trips.txt"))
    route_fields, trip_fields = list(routes[0]), list(trips[0])
    assert "route_short_name" in route_fields, "expects the Sept 2026+ feed format"

    ends = {}  # trip_id -> [min_seq, first_stop, max_seq, last_stop]
    for r in rows("stop_times.txt"):
        q, e = int(r["stop_sequence"]), ends.get(r["trip_id"])
        if e is None:
            ends[r["trip_id"]] = [q, r["stop_id"], q, r["stop_id"]]
        else:
            if q < e[0]: e[0], e[1] = q, r["stop_id"]
            if q > e[2]: e[2], e[3] = q, r["stop_id"]

    by_official = collections.defaultdict(list)
    for t in trips:
        by_official[t["route_id"]].append(t)

    # Label every official route_id with a route number. Trust routes.txt when its
    # short name is a route number; otherwise take the number most of its trips carry.
    label, relabelled = {}, 0
    for r in routes:
        sn = r["route_short_name"].strip().upper()
        if route_number(sn) == sn:
            label[r["route_id"]] = sn
            continue
        votes = collections.Counter(filter(None, (route_number(t["trip_short_name"]) for t in by_official[r["route_id"]])))
        label[r["route_id"]] = votes.most_common(1)[0][0] if votes else None
        relabelled += bool(votes)

    merged = collections.defaultdict(list)
    for t in trips:
        t["_official"] = t["route_id"]
        t["_first"], t["_last"] = stops[ends[t["trip_id"]][1]], stops[ends[t["trip_id"]][3]]
        t["route_id"] = label[t["route_id"]] or t["route_id"]  # no number anywhere: leave the official route alone
        t["trip_headsign"] = headsign(t["_last"][0])
        merged[t["route_id"]].append(t)

    official = {r["route_id"]: r for r in routes}
    new_routes = []
    for rid, ts in merged.items():
        (a, b), _ = collections.Counter((t["_first"], t["_last"]) for t in ts).most_common(1)[0]
        ax, ay = b[1] - a[1], b[2] - a[2]
        for t in ts:
            # direction 0 = heading the same way as the route's most common trip.
            # ponytail: straight-line test on end stops; loops (first == last) all land in 0. Use shapes if loops matter.
            dot = (t["_last"][1] - t["_first"][1]) * ax + (t["_last"][2] - t["_first"][2]) * ay
            t["direction_id"] = "0" if dot >= 0 else "1"
        busiest = official[collections.Counter(t["_official"] for t in ts).most_common(1)[0][0]]
        numbered = label[busiest["route_id"]] is not None
        new_routes.append({**busiest, "route_id": rid,
                           "route_short_name": rid if numbered else busiest["route_short_name"],
                           "route_long_name": busiest["route_long_name"].split(" - ", 1)[-1]})

    def table(fields, data):
        buf = io.StringIO()
        w = csv.DictWriter(buf, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        w.writeheader(); w.writerows(data)
        return buf.getvalue()

    trip_fields.insert(trip_fields.index("trip_short_name"), "trip_headsign")
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for n in zin.namelist():
            if n not in ("routes.txt", "trips.txt"):
                zout.writestr(n, zin.read(n))
        zout.writestr("routes.txt", table(route_fields, new_routes))
        zout.writestr("trips.txt", table(trip_fields, trips))

    out = zipfile.ZipFile(dst)
    new_trips = list(csv.DictReader(io.TextIOWrapper(out.open("trips.txt"), encoding="utf-8")))
    ids = {r["route_id"] for r in csv.DictReader(io.TextIOWrapper(out.open("routes.txt"), encoding="utf-8"))}
    assert len(ids) == len(new_routes), "duplicate route_id"
    assert len(new_trips) == len(trips) and {t["trip_id"] for t in new_trips} == {t["trip_id"] for t in trips}
    assert all(t["route_id"] in ids and t["trip_headsign"] and t["direction_id"] in "01" for t in new_trips)
    assert all(out.read(n) == zin.read(n) for n in zin.namelist() if n not in ("routes.txt", "trips.txt"))

    unnumbered = [r for r in routes if label[r["route_id"]] is None]
    both = sum(1 for ts in merged.values() if len({t["direction_id"] for t in ts}) == 2)
    print(f"routes: {len(routes)} official -> {len(new_routes)} merged ({both} run both directions)")
    print(f"malformed route names fixed from trip names: {relabelled}; left as published: {len(unnumbered)}")
    print(f"dropped: {sum(1 for r in routes if r['route_id'] not in by_official)} official routes with no trips")
    print("left as published:", [(r["route_short_name"], r["route_long_name"][:50]) for r in unnumbered][:12])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
