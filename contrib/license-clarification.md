# License-clarification ask — TGSRTC bus GTFS

**You send this.** Draft, not sent by anyone. This replaces the earlier
"relicense to CC-BY" idea, which was wrong: the Telangana portal *already* tags the
feed GODL-India. The real problem is that the publisher states **two conflicting
licenses**, so nobody can tell what actually governs. Clearing that up is the useful
civic contribution.

**The conflict (both from the Telangana government, same dataset):**

| Source | License it states |
|---|---|
| TGSRTC Terms of Use PDF (attached to the feed via the form) | *"used for non-commercial applications"* |
| `data.telangana.gov.in` portal dataset entry | **GODL-India** (Government Open Data License – India) — permits commercial use with attribution |

These are incompatible. Under non-commercial terms the feed can't enter open catalogues
(Mobility Database) or OpenStreetMap; under GODL-India it can. Downstream reusers currently
have no safe answer.

**Send to:** `opendata@telangana.gov.in` (Open Data Unit, ITE&C Dept)
**Cc / or post to:** `telangana-open-data-community` Google group
**Best as:** a reply on your existing 2026-12-13 thread about the bus feed quality.

---

**Subject:** TGSRTC bus GTFS — conflicting licence statements, request to reconcile

Hello,

Following up on my earlier note about the TGSRTC bus GTFS feed. One point blocks wider
reuse: the feed carries **two conflicting licence statements**.

- The Terms of Use document attached to the feed (via
  https://www.tgsrtc.telangana.gov.in/open-data) says the data is for
  *"non-commercial applications."*
- The same dataset on the Telangana Open Data Portal
  (https://data.telangana.gov.in) is tagged **Government Open Data License – India
  (GODL-India)**, which permits commercial use with attribution.

A reuser can't tell which governs. It matters a great deal: under GODL-India the feed can
be carried by open catalogues such as the Mobility Database and by OpenStreetMap-based
tools, and so reach the navigation apps Hyderabad commuters already use; under the
non-commercial terms it cannot.

**Request:** could the Open Data Unit and TGSRTC confirm which licence applies and make
the two sources consistent? If the intent is open reuse, aligning both on **GODL-India**
(or another open licence) — and updating the Terms of Use PDF to match — would resolve it.
Attribution to TGSRTC would of course remain, and no endorsement is implied.

Happy to help on the GTFS side; I maintain some open tooling for cleaning and validating
the feed and would gladly share it.

Thank you.

Best regards,
[Your name]
[getnesto.com email]

---

## Notes for you

- If they confirm **GODL-India**: the corrected (regrouped) feed becomes commons-eligible.
  Next step is contributing it to the Mobility Database with the GODL-India licence URL and
  the TGSRTC attribution line — see `mdb-3361-license-fix.md`.
- If they confirm **non-commercial**: the feed stays out of the commons; the tooling still
  helps anyone process their own copy.
- Either way, getting a single authoritative answer is the win.
