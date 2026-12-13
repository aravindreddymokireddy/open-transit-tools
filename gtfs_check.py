import csv, sys, os, collections
g = sys.argv[1]
def rd(n):
    p = os.path.join(g, n)
    return list(csv.DictReader(open(p, encoding="utf-8-sig", newline=""))) if os.path.exists(p) else None
opt = ["shapes.txt", "fare_attributes.txt", "fare_rules.txt", "translations.txt", "transfers.txt", "frequencies.txt", "calendar_dates.txt", "feed_info.txt"]
print("MISSING optional files:", [f for f in opt if not os.path.exists(os.path.join(g, f))])
stops, routes, trips = rd("stops.txt"), rd("routes.txt"), rd("trips.txt")
print("stops cols:", list(stops[0])); print("routes cols:", list(routes[0])); print("trips cols:", list(trips[0]))
print("sample stop:", stops[0]); print("sample route:", routes[0]); print("sample trip:", trips[0])
bad = [s for s in stops if not s.get("stop_lat") or not s.get("stop_lon") or abs(float(s["stop_lat"])) < 1]
lat = [float(s["stop_lat"]) for s in stops if s not in bad]; lon = [float(s["stop_lon"]) for s in stops if s not in bad]
print(f"stops={len(stops)} bad_coords={len(bad)} lat[{min(lat):.3f},{max(lat):.3f}] lon[{min(lon):.3f},{max(lon):.3f}]")
# ponytail: crude Hyderabad metro-region box, not a real boundary
out = [s for s in stops if s not in bad and not (16.8 <= float(s["stop_lat"]) <= 18.0 and 77.8 <= float(s["stop_lon"]) <= 79.2)]
print("stops outside Hyderabad box:", len(out), [(s["stop_name"], s["stop_lat"], s["stop_lon"]) for s in out[:5]])
names = collections.Counter(s["stop_name"].strip().lower() for s in stops)
print("distinct stop names:", len(names), "| names used >2 times:", sum(1 for n in names.values() if n > 2), names.most_common(5))
xy = collections.Counter((round(float(s["stop_lat"]), 5), round(float(s["stop_lon"]), 5)) for s in stops if s not in bad)
print("stop_ids sharing an identical coordinate:", sum(n for n in xy.values() if n > 1))
print("non-ASCII (Telugu) stop names:", sum(1 for s in stops if not s["stop_name"].isascii()))
print("route_type:", collections.Counter(r.get("route_type") for r in routes))
print("routes missing long_name:", sum(1 for r in routes if not r.get("route_long_name")), "| missing short_name:", sum(1 for r in routes if not r.get("route_short_name")))
rt = collections.Counter(t["route_id"] for t in trips)
print("routes with 0 trips:", sum(1 for r in routes if r["route_id"] not in rt), "| trips/route median:", sorted(rt.values())[len(rt)//2], "max:", max(rt.values()))
print("trips with headsign:", sum(1 for t in trips if t.get("trip_headsign")), "/", len(trips), "| with shape_id:", sum(1 for t in trips if t.get("shape_id")))
used = set(); tids = set(); n = 0; notime = 0; hdr = None
with open(os.path.join(g, "stop_times.txt"), encoding="utf-8-sig", newline="") as f:
    r = csv.DictReader(f); hdr = r.fieldnames
    for row in r:
        n += 1; used.add(row["stop_id"]); tids.add(row["trip_id"])
        if not row.get("arrival_time"): notime += 1
print("stop_times cols:", hdr)
print(f"stop_times={n} without arrival_time={notime} | stops never served={sum(1 for s in stops if s['stop_id'] not in used)} | trips without stop_times={sum(1 for t in trips if t['trip_id'] not in tids)}")
