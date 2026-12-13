# OSM data fixes: Hyderabad transit (small, exact)

Two quick OSM corrections the gap scan turned up. Both are **edit-in-place
fixes to existing OSM objects** — no feed data involved, no licence question.
Element ids are from a December 2026 scan; re-check them in iD/JOSM before
editing, since ids and memberships can change.

---

## 1. MMTS route name typo — Ramchandrapuram → Ramachandrapuram

One MMTS route relation misspells the terminus. The authoritative spelling is
the station node itself:

- Station node: `node/6598047610` — `name=Ramachandrapuram TS`, `ref=RCPT`.
  → correct form is **Ramachandrapuram** (with the middle `a`).

Relations:

| Relation | Current `name` | Action |
|---|---|---|
| `relation/17941856` | `Hyderabad MMTS: Falaknuma → Ramachandrapuram` | OK — leave |
| `relation/17941909` | `Hyderabad MMTS: Ramchandrapuram → Falaknuma` | **Fix** → `Hyderabad MMTS: Ramachandrapuram → Falaknuma` |

Fix: edit `relation/17941909`'s `name` tag only (and its `from`/`to` if either
carries the misspelling). Trivial, no geometry change.

---

## 2. Duplicate metro station nodes

Three stations are mapped **twice** — a properly-named node and a sloppy
later-added `… Metro` / lowercase duplicate within metres of it. Routers and
concordances see two stations where there is one.

| Station | Keep (clean) | Stray duplicate | Apart |
|---|---|---|---|
| Balanagar | `node/11738179199` `Balanagar` | `node/12596350332` `Balanagar Metro` | ~6 m |
| Kukatpally | `node/7040366286` `Kukatpally` | `node/12596336335` `Kukatpally Metro` | ~14 m |
| Miyapur | `node/11737669097` `Miyapur` | `node/12596333395` `miyapur metro` | ~30 m |

### Procedure (do NOT just delete)

For each pair, before removing anything:

1. **Check route-relation membership.** Open both nodes; see which is a member
   of the `route=subway` line relation(s). The relation member is the one that
   must survive — deleting it silently breaks the line. If the *stray* is the
   member and the clean node is not, keep the stray's geometry but fix its
   `name`, or re-point the relation to the clean node first.
2. **Merge tags onto the survivor** (in JOSM: select both → `Merge nodes`,
   keep the clean `name`). Carry over anything the stray has that the survivor
   lacks (`ref`, `wheelchair`, operator, etc.).
3. **Delete the loser** only after its relation memberships are moved.
4. Leave a changeset comment: `merge duplicate Hyderabad Metro station node`.

Default survivor = the clean-named node in the table, unless step 1 shows the
stray holds the relation membership.

---

## 3. Naming drift (rename, not a duplicate)

- `node/11737669100` — `name=L. B. Nagar Metro Station`. Single node, no
  duplicate. Normalise to the line's convention: **`L. B. Nagar`** (match the
  other 56 stations, which don't carry the `Metro Station` suffix). Keep any
  `name:te` / local-script tag.

---

Do these while merging nodes for the entrance/platform/ref-code survey
(`osm-metro-entrances.md`) — the duplicate merge in §2 must happen **before**
you attach `stop_area` relations, or they bind to the wrong node.
