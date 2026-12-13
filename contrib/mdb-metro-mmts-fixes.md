# Mobility Database fixes: Hyderabad metro (mdb-2457) & MMTS (mdb-921)

Hyderabad metro and MMTS are **already in** the Mobility Database — they do not
need new source entries. Both existing entries carry errors. This guide splits
them into what's **clean to submit now** and what's **gated** on verification
or the licence question.

Repo: `github.com/MobilityData/mobility-database-catalogs`
Files:
- `catalogs/sources/gtfs/schedule/in-andhra-pradesh-hyderabad-metro-rail-gtfs-2457.json`
- `catalogs/sources/gtfs/schedule/in-andhra-pradesh-hyderabad-multi-modal-transport-system-gtfs-921.json`

PR title must contain `[SOURCES]`. First-time-contributor PRs wait on a
maintainer to approve the workflow run (same as mdb-3361 / PR #1884).

---

## A. Clean now — factual correctness, no licence dependency

Submit as one `[SOURCES]` PR. Nothing here touches the licence question.

### A1. Wrong state — both entries say "Andhra Pradesh"

Hyderabad has been in **Telangana** since the 2014 state bifurcation. Both
entries are stale.

In **both** files:

```json
"subdivision_name": "Andhra Pradesh"
```
→
```json
"subdivision_name": "Telangana"
```

(The bus entry mdb-3361 already has `"Telangana"` correct — these two were
missed.) The filenames embed `andhra-pradesh`; renaming a catalog file is a
larger change the maintainers may prefer to handle — fix the `subdivision_name`
field and leave the filename unless they ask.

### A2. Metro (mdb-2457) bounding box is all null

```json
"bounding_box": {
    "minimum_latitude": null,
    "maximum_latitude": null,
    "minimum_longitude": null,
    "maximum_longitude": null,
    "extracted_on": "2025-04-15T18:19:27+00:00"
}
```
→ computed from the metro GTFS stops (705 stops, facts, not copyrightable):
```json
"bounding_box": {
    "minimum_latitude": 17.349350,
    "maximum_latitude": 17.498897,
    "minimum_longitude": 78.372410,
    "maximum_longitude": 78.560497,
    "extracted_on": "2026-12-13T00:00:00+00:00"
}
```
Set `extracted_on` to the date you actually pull. MobilityData often
auto-extracts bbox on ingest, so confirm they want it hand-filled first — but a
null box helps no one.

### A3. Metro (mdb-2457) download URL is a Google Drive link

```json
"direct_download": "https://drive.usercontent.google.com/u/0/uc?id=15yr-...&export=download"
```

Drive user-content links rot and rate-limit. Mark it, as the bus entry does:

```json
"is_producer_url_unstable": "True"
```

---

## B. Gated — verify or wait on the licence

Do **not** bundle these into the clean PR.

### B1. MMTS (mdb-921) licence URL is wrong

```json
"license": "https://hmrl.co.in/open-data.html"
```

MMTS is suburban rail (South Central Railway / state), **not** Hyderabad Metro
Rail. Pointing its licence at HMRL is the same class of error as the bus feed's
(fixed in PR #1884). But the correct target is unresolved — the MMTS feed came
via the Telangana open-data form, so it falls under the same
non-commercial-vs-GODL-India contradiction. Hold until `license-clarification.md`
resolves, then set the right URL.

### B2. Metro (mdb-2457) licence URL — probably correct, verify

```json
"license": "https://hmrl.co.in/open-data.html"
```

Unlike the bus feed, the metro feed **is** HMRL's, so an HMRL licence URL is
plausibly right here. But confirm the page still resolves — it may now be
`https://hmrl.co.in/open-data/` (trailing slash, no `.html`). Fix only the URL
form if it 404s; don't change the domain.

### B3. MMTS (mdb-921) redirects to the bus feed — conceptually wrong

```json
"status": "deprecated",
"redirect": [ { "id": "3361", "comment": " " } ]
```

mdb-921 is deprecated (the MMTS feed is the stale 2019 file, calendar expired
2020-04-01) — fine. But it **redirects to mdb-3361, which is the TGSRTC *bus*
feed.** A consumer following that redirect for suburban-rail data gets buses.
There is no current MMTS replacement feed, so the redirect has no correct
target. Raise this as a **question/issue** to the maintainers (propose:
deprecated with no redirect, until a live MMTS feed exists) rather than a
silent edit — it's a judgment call on their deprecation model, not a typo.

---

## Suggested sequencing

1. **Now:** one `[SOURCES]` PR with A1 (+ A2, A3 if maintainers want bbox
   hand-filled) — purely factual, should merge like #1884.
2. **After licence reply:** B1, and B2 if the URL 404s.
3. **As an issue:** B3, for maintainer judgment.
