"""Find walkable interchanges between Hyderabad bus stops, metro stations and MMTS stations.

Writes one row per direction, GTFS transfers.txt columns plus feed, name and distance.
Stop ids are each feed's own, so `from_feed`/`to_feed` say which feed an id belongs to.

usage: python3 build_transfers.py bus.zip metro.zip mmts.zip transfers.csv
"""
import csv, io, math, sys, zipfile

MAX_M = 400                                         # straight-line walk limit
WALK = 1.3 / 1.2                                    # seconds per straight-line metre: 30% detour at 1.2 m/s
STATION_S = {"bus": 0, "metro": 120, "mmts": 120}   # stairs, concourse, footbridge
# ponytail: straight-line distance and flat station penalties are estimates, not surveyed walks.
# Route over OpenStreetMap footpaths when an app needs door-to-platform accuracy.


def metres(a, b):
    p = math.pi / 180
    x = math.sin((b[0] - a[0]) * p / 2) ** 2 + math.cos(a[0] * p) * math.cos(b[0] * p) * math.sin((b[1] - a[1]) * p / 2) ** 2
    return 12742000 * math.asin(math.sqrt(x))


assert 150 < metres((17.4126, 78.4610), (17.41298, 78.4625)) < 170  # ~160 m apart in Khairatabad


def places(path, feed):
    """[(feed, stop_id, name, [points])]. A metro station's points are its entrances, so distance runs to the nearest gate."""
    rows = list(csv.DictReader(io.TextIOWrapper(zipfile.ZipFile(path).open("stops.txt"), encoding="utf-8-sig", newline="")))
    pt = lambda s: (float(s["stop_lat"]), float(s["stop_lon"]))
    if "location_type" not in rows[0]:
        return [(feed, s["stop_id"], " ".join(s["stop_name"].split()), [pt(s)]) for s in rows]
    out = []
    for s in rows:
        if s["location_type"] == "1":
            gates = [pt(e) for e in rows if e["location_type"] == "2" and e["parent_station"] == s["stop_id"]]
            out.append((feed, s["stop_id"], s["stop_name"], gates or [pt(s)]))
    return out


def main(bus_zip, metro_zip, mmts_zip, dst):
    bus, metro, mmts = places(bus_zip, "bus"), places(metro_zip, "metro"), places(mmts_zip, "mmts")
    near = 0.005  # ~550 m of latitude: skip the exact maths for far-apart points
    links = []
    for group_a, group_b in ((metro, bus), (mmts, bus), (metro, mmts)):
        for a in group_a:
            for b in group_b:
                d = min((metres(p, q) for p in a[3] for q in b[3] if abs(p[0] - q[0]) < near and abs(p[1] - q[1]) < near), default=None)
                if d is not None and d <= MAX_M:
                    links.append((a, b, d))

    fields = ["from_feed", "from_stop_id", "from_stop_name", "to_feed", "to_stop_id", "to_stop_name",
              "distance_m", "transfer_type", "min_transfer_time"]
    with open(dst, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(fields)
        for a, b, d in sorted(links, key=lambda l: (l[0][0], l[0][2], l[2])):
            secs = round(d * WALK) + STATION_S[a[0]] + STATION_S[b[0]]
            for x, y in ((a, b), (b, a)):  # GTFS wants each direction listed
                w.writerow([x[0], x[1], x[2], y[0], y[1], y[2], round(d), 2, secs])

    pairs = {(a[0], a[1], b[0], b[1]) for a, b, _ in links}
    for station in ("BTNR", "MXT", "KQD", "SC", "BMT", "LKPL", "HYB"):  # the seven known metro-MMTS interchanges
        assert any(p[0] == "metro" and p[3] == station for p in pairs), f"missing metro link for MMTS {station}"

    def coverage(stations, other):
        linked = {(a[0], a[1]) for a, b, _ in links if b[0] == other} | {(b[0], b[1]) for a, b, _ in links if a[0] == other}
        return [s[2] for s in stations if (s[0], s[1]) not in linked]

    print(f"links within {MAX_M} m: {len(links)} ({len(links) * 2} rows)")
    for kind in (("metro", "bus"), ("mmts", "bus"), ("metro", "mmts")):
        print(f"  {kind[0]}-{kind[1]}: {sum(1 for a, b, _ in links if (a[0], b[0]) == kind)}")
    print(f"metro stations with no bus stop in range: {coverage(metro, 'bus')}")
    print(f"MMTS stations with no bus stop in range ({len(coverage(mmts, 'bus'))} of {len(mmts)}): {coverage(mmts, 'bus')}")


if __name__ == "__main__":
    main(*sys.argv[1:5])
