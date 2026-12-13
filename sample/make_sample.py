"""Generate tiny SYNTHETIC GTFS feeds for demoing the tools. No real transit data.

Writes bus.zip, metro.zip, mmts.zip next to this script. The data is invented but
shaped like the real Hyderabad feeds, including the quirks the tools exist to fix:
- bus: routes over-split per pattern (one number -> several route_ids), trips with
  no headsign, a malformed route name recoverable from its trip names, "Twd" stop names.
- metro: GTFS station/entrance rows (location_type 1/2) so transfers walk to the gate.
- mmts: plain stops, placed near the metro stations so interchanges are found.

Coordinates are real-ish Hyderabad points so distances come out sane; names/ids are not.

usage: python3 make_sample.py
"""
import csv, io, os, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))


def write_zip(name, tables):
    """tables: {filename: (fieldnames, [row dicts])}."""
    with zipfile.ZipFile(os.path.join(HERE, name), "w", zipfile.ZIP_DEFLATED) as z:
        for fn, (fields, rows) in tables.items():
            buf = io.StringIO()
            w = csv.DictWriter(buf, fieldnames=fields, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
            z.writestr(fn, buf.getvalue())


AGENCY = (["agency_id", "agency_name", "agency_url", "agency_timezone"],
          [{"agency_id": "SAMPLE", "agency_name": "Sample Transit", "agency_url": "https://example.org",
            "agency_timezone": "Asia/Kolkata"}])
CALENDAR = (["service_id", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday",
             "start_date", "end_date"],
            [{"service_id": "WD", **{d: "1" for d in ("monday", "tuesday", "wednesday", "thursday",
              "friday", "saturday", "sunday")}, "start_date": "20260101", "end_date": "20301231"}])

# Seven clusters: an MMTS stop (code the real feed uses) with a metro station ~110 m away.
# build_transfers.py asserts each of these MMTS codes links to a metro station.
CLUSTERS = [
    ("SC",   17.4400, 78.4983), ("BTNR", 17.4239, 78.4738), ("MXT",  17.4126, 78.4610),
    ("KQD",  17.4000, 78.4800), ("BMT",  17.3850, 78.4900), ("LKPL", 17.4950, 78.3080),
    ("HYB",  17.3840, 78.4740),
]


def make_metro():
    stops = []
    for i, (_, lat, lon) in enumerate(CLUSTERS, 1):
        sid = f"MET{i}"
        stops.append({"stop_id": sid, "stop_name": f"Metro Station {i}", "stop_lat": f"{lat+0.0010:.6f}",
                      "stop_lon": f"{lon:.6f}", "location_type": "1", "parent_station": ""})
        stops.append({"stop_id": f"ENT{i}", "stop_name": f"Metro Station {i} Gate A",
                      "stop_lat": f"{lat+0.0011:.6f}", "stop_lon": f"{lon+0.0001:.6f}",
                      "location_type": "2", "parent_station": sid})
    write_zip("metro.zip", {
        "agency.txt": AGENCY, "calendar.txt": CALENDAR,
        "stops.txt": (["stop_id", "stop_name", "stop_lat", "stop_lon", "location_type", "parent_station"], stops),
    })


def make_mmts():
    stops = [{"stop_id": code, "stop_name": f"{code} MMTS", "stop_lat": f"{lat:.6f}", "stop_lon": f"{lon:.6f}"}
             for code, lat, lon in CLUSTERS]
    write_zip("mmts.zip", {
        "agency.txt": AGENCY, "calendar.txt": CALENDAR,
        "stops.txt": (["stop_id", "stop_name", "stop_lat", "stop_lon"], stops),
    })


def make_bus():
    # Bus stops: B1..B3 sit in clusters 1-3 (so they link to metro + mmts); B4,B5 are elsewhere.
    bus_stops = [
        ("B1", "Koti Twd Secunderabad", 17.4405, 78.4988),
        ("B2", "Paradise Twd Koti", 17.4244, 78.4743),
        ("B3", "Lakdikapul Twd Mehdipatnam", 17.4131, 78.4615),
        ("B4", "Charminar", 17.3616, 78.4747),
        ("B5", "Afzalgunj Twd Charminar", 17.3730, 78.4760),
    ]
    stops = [{"stop_id": s, "stop_name": n, "stop_lat": f"{la:.6f}", "stop_lon": f"{lo:.6f}"}
             for s, n, la, lo in bus_stops]

    # routes.txt: "10H" split into two route_ids (over-split); "90B/U" normal; one malformed
    # short_name whose number ("218C") must be recovered from its trips.
    routes = [
        {"route_id": "R_10H_a", "route_short_name": "10H", "route_long_name": "Koti - Secunderabad", "route_type": "3"},
        {"route_id": "R_10H_b", "route_short_name": "10H", "route_long_name": "Secunderabad - Koti", "route_type": "3"},
        {"route_id": "R_90",    "route_short_name": "90B/U", "route_long_name": "Lakdikapul - Charminar", "route_type": "3"},
        {"route_id": "R_X",     "route_short_name": "GITAM UNIVERSITY", "route_long_name": "Isnapur - Kachiguda", "route_type": "3"},
    ]

    # trips: no trip_headsign (the tool adds it), direction_id all 0 (the tool derives it).
    trips = [
        {"route_id": "R_10H_a", "service_id": "WD", "trip_id": "T1", "trip_short_name": "10H_KOTI_SECBAD", "direction_id": "0"},
        {"route_id": "R_10H_b", "service_id": "WD", "trip_id": "T2", "trip_short_name": "10H_SECBAD_KOTI", "direction_id": "0"},
        {"route_id": "R_90",    "service_id": "WD", "trip_id": "T3", "trip_short_name": "90B/U_LKPL_CHARMINAR", "direction_id": "0"},
        {"route_id": "R_X",     "service_id": "WD", "trip_id": "T4", "trip_short_name": "218C_ISNAPUR_KACHIGUDA", "direction_id": "0"},
    ]

    # stop_times: give each trip 2 stops so first/last stops (and so headsign + direction) resolve.
    seq = [("T1", "B1", "B2"), ("T2", "B2", "B1"), ("T3", "B3", "B4"), ("T4", "B5", "B4")]
    stop_times = []
    for tid, a, b in seq:
        stop_times.append({"trip_id": tid, "arrival_time": "08:00:00", "departure_time": "08:00:00",
                           "stop_id": a, "stop_sequence": "1"})
        stop_times.append({"trip_id": tid, "arrival_time": "08:30:00", "departure_time": "08:30:00",
                           "stop_id": b, "stop_sequence": "2"})

    write_zip("bus.zip", {
        "agency.txt": AGENCY, "calendar.txt": CALENDAR,
        "stops.txt": (["stop_id", "stop_name", "stop_lat", "stop_lon"], stops),
        "routes.txt": (["route_id", "route_short_name", "route_long_name", "route_type"], routes),
        "trips.txt": (["route_id", "service_id", "trip_id", "trip_short_name", "direction_id"], trips),
        "stop_times.txt": (["trip_id", "arrival_time", "departure_time", "stop_id", "stop_sequence"], stop_times),
    })


if __name__ == "__main__":
    make_bus(); make_metro(); make_mmts()
    print("wrote sample/bus.zip, sample/metro.zip, sample/mmts.zip")
