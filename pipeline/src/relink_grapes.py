"""Rebuild the grape -> region back-links (data/grapes/<id>.json "regions") and the index counts from the region records.

A grape page lists the areas whose rules name it: permitted, main or secondary grapes, and the grapes in the French
role lists. Steps that change those lists (the Italian article 2 trim, the single-document reads) run before this, so the
back-links always follow the region records. Run before build_web.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
RD, GD = ROOT / "data" / "regions", ROOT / "data" / "grapes"


def ids_in(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "id" and isinstance(v, str):
                yield v
            else:
                yield from ids_in(v)
    elif isinstance(o, list):
        for v in o:
            yield from ids_in(v)


# Two VIVC varieties share the prime name CARTER (2130 interspecific, 26649 also called MAMMOTH GLOBE):
# the second gets its VIVC number in its name so the two pages can be told apart.
SAME_NAME = {"carter-26649": "Carter (VIVC 26649)"}


def main():
    fwd = {}
    for f in RD.glob("*.json"):
        if f.name == "index.json":
            continue
        r = json.loads(f.read_text())
        g = r.get("grapes") or {}
        s = set(g.get("permitted") or []) | set(g.get("principal") or []) | set(g.get("secondary") or [])
        s |= set(ids_in(g.get("roles") or [])) | set(g.get("roles_not_in_version") or [])
        for x in s:
            fwd.setdefault(x, set()).add(r["id"])
    changed = 0
    counts = {}
    for f in GD.glob("*.json"):
        if f.name == "index.json":
            continue
        d = json.loads(f.read_text())
        if not isinstance(d, dict) or "id" not in d:
            continue
        want = sorted(fwd.get(d["id"], ()))
        counts[d["id"]] = len(want)
        if d["id"] in SAME_NAME and d.get("display_name") != SAME_NAME[d["id"]]:
            d["display_name"] = SAME_NAME[d["id"]]
            d["regions"] = None  # forces a rewrite below
        if (d.get("regions") or []) != want or d["regions"] is None:
            d["regions"] = want
            f.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
            changed += 1
    ix_f = GD / "index.json"
    ix_raw = ix_f.read_text()
    ix = json.loads(ix_raw)
    for e in ix:
        if e["id"] in SAME_NAME:
            e["name"] = SAME_NAME[e["id"]]
        if e["id"] in counts:
            e["n_regions"] = counts[e["id"]]
    ix_f.write_text(json.dumps(ix, ensure_ascii=False, separators=(",", ":")) + ("\n" if ix_raw.endswith("\n") else ""))
    print(f"grape back-links rebuilt: {changed} grape files changed")


if __name__ == '__main__':
    main()
