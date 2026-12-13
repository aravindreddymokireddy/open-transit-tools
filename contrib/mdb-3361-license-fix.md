# Mobility Database: fix the licence URL on `mdb-3361` (Hyderabad TGSRTC Bus)

**Status:** ready to submit. You submit (needs your GitHub account or the web form).
**Verified:** 2026-12-13 against <https://mobilitydatabase.org/feeds/mdb-3361>.

## The problem

`mdb-3361` ("Hyderabad TGSRTC Bus", an *official* feed) carries a **wrong licence URL**:

| Field | Current (wrong) | Correct |
|---|---|---|
| `urls.license` | `https://hmrl.co.in/open-data.html` | `https://www.tgsrtc.telangana.gov.in/open-data` |

`hmrl.co.in` is **Hyderabad Metro Rail**, a different operator. The licence shown for a
**TGSRTC bus** feed should point at TGSRTC's own open-data / terms page. Looks like a
copy-paste error from the sibling metro entry. This is a pure metadata correction — no
feed data is added, modified or redistributed, and the catalog metadata is CC0.

## Route A — GitHub PR (preferred)

1. Fork <https://github.com/MobilityData/mobility-database-catalogs> and clone your fork.
2. Install the repo's tooling per its README (uses `pip` + the `tools.operations` module).
3. Run the update operation (confirm the exact parameter names in
   `tools/operations.py` — the repo exposes `update_gtfs_schedule_source`):

   ```python
   from tools.operations import update_gtfs_schedule_source

   update_gtfs_schedule_source(
       mdb_source_id="mdb-3361",
       license_url="https://www.tgsrtc.telangana.gov.in/open-data",
   )
   ```

   This rewrites the per-source JSON under
   `catalogs/sources/gtfs/schedule/mdb-3361.json` (field `urls.license`). If you prefer,
   edit that one field by hand instead of running the op — same result.
4. Commit, push, open a **draft PR**. Title **must** contain `[SOURCES]`, e.g.:
   `[SOURCES] Fix licence URL on mdb-3361 (TGSRTC bus — was pointing at HMRL metro)`
5. PR body — paste this:

   > The licence URL on `mdb-3361` (Hyderabad TGSRTC Bus) points at
   > `https://hmrl.co.in/open-data.html`, which is Hyderabad **Metro Rail**, a different
   > operator. The correct licence page for the TGSRTC **bus** feed is
   > `https://www.tgsrtc.telangana.gov.in/open-data`. This PR corrects `urls.license`
   > only; the producer/download URL and all other fields are unchanged.

6. When the repo's CI checks pass, convert the draft to ready-for-review.
   MobilityData typically responds within ~1 week.

## Route B — web form (no GitHub)

Use the "update a data source" form: <https://database.mobilitydata.org/update-a-data-source>
(linked from the repo's `CONTRIBUTING.md`). Give:

- **Source ID:** `mdb-3361`
- **Field to change:** licence URL (`urls.license`)
- **New value:** `https://www.tgsrtc.telangana.gov.in/open-data`
- **Reason:** currently points at HMRL (metro), should be TGSRTC (bus) — see table above.

## Secondary item (raise, don't block on it)

`mdb-3361`'s producer URL currently serves the **Feb 2026** edition (via a
`data.opencity.in` mirror). TGSRTC has since published a **Sept 2026** edition
(`Telangana_opendata_gtfs_TGSRTC_25_September_2026.zip`). Pointing the catalog at the
newer edition would be valuable — **but** the Sept feed is distributed via an
email-gated form with no stable public direct-download URL, and MobilityData's entry
needs a stable `direct_download` URL. So this is only actionable once a stable public
URL for the Sept edition exists (e.g. a refreshed opencity.in mirror). Worth mentioning
to MobilityData / opencity, not worth blocking the licence fix on.

Do **not** submit the regrouped/merged feed here yet — its licence is unresolved
(the publisher states both non-commercial *and* GODL-India; see `../README.md` →
*Data and licensing* and `license-clarification.md`). Once the publisher confirms
GODL-India, the merged feed becomes commons-eligible and can be contributed with the
GODL-India licence URL plus the TGSRTC attribution line.
