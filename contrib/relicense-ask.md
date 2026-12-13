# Relicensing ask — TGSRTC bus GTFS to an open licence

**You send this.** It's a draft, not sent by anyone yet. This is the Track A move that
actually frees the corrected feed for the commons — without it, the non-commercial
licence blocks Mobility Database / OpenStreetMap / mainstream trip planners.

**Send to:** `opendata@telangana.gov.in` (Open Data Unit, ITE&C Dept)
**Cc / or post to:** `telangana-open-data-community` Google group
**Best as:** a reply on your existing 2026-12-13 thread about the bus feed quality, so
it reads as one continued contribution.

---

**Subject:** TGSRTC bus GTFS — request to adopt an open licence (CC-BY 4.0)

Hello,

Following up on my earlier note about the TGSRTC bus GTFS feed quality (route
over-splitting, missing directions and headsigns).

One licensing point that limits the feed's public impact: the current terms are
**non-commercial use only**. GTFS data delivers most of its public benefit downstream —
in trip planners, Google Maps, Transit, Citymapper, OpenStreetMap-based tools and
independent civic apps — and most of those are operated commercially. A
non-commercial restriction keeps the feed out of exactly the places where
Hyderabad commuters would actually use it. It also blocks it from open catalogues such
as the Mobility Database and from OpenStreetMap, whose licence (ODbL) is incompatible
with non-commercial data.

**Request:** could TGSRTC and the Open Data Unit consider relicensing the bus GTFS under
**Creative Commons Attribution 4.0 (CC-BY 4.0)**, or an equivalent open licence?

This keeps everything TGSRTC likely cares about:

- **Attribution stays mandatory** — CC-BY requires every user to credit TGSRTC, so the
  line *"Contains data provided by Telangana State Road Transport Corporation (TGSRTC)"*
  is preserved by the licence itself.
- **No implied endorsement** — CC-BY does not grant any endorsement; that can also be
  stated explicitly.
- It only removes the non-commercial bar, which is what currently keeps the data out of
  mainstream navigation apps and open datasets.

This is the common choice for transit agencies worldwide precisely so that Google Maps,
OpenStreetMap and third-party planners can carry their services. Adopting it would let
Hyderabad's bus network appear in the apps people already use, at no cost to the
corporation.

Happy to help with the GTFS side in any way useful — I've been working on open tooling
to clean and validate the feed and would gladly share it.

Thank you for considering this.

Best regards,
[Your name]
[getnesto.com email]

---

## Notes for you

- Keep it to the licence ask; the feed-quality fixes are a separate (already-sent) thread.
- If they ask "why not just keep NC and grant exceptions" — exceptions don't scale and
  OSM/Mobility Database still can't touch NC data regardless of per-app permissions.
- If TGSRTC agrees, the follow-on is: update the `mdb-3361` licence URL to the new CC-BY
  statement (see `mdb-3361-license-fix.md`), and *then* the regrouped feed can legally be
  contributed to the commons.
