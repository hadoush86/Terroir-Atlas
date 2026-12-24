"""Second pass over grape names that the first link step left unmatched because no VIVC prime name was an exact match.

Each name is looked up again among every name VIVC gives a variety (prime name and synonyms, as held in the atlas grape
list), with "S" read as "San" (abbreviated saint names). A name is linked only when it fits exactly one variety, or
when of the varieties it fits exactly one is already on the area's list (the name is then another name for a grape
already listed). The specification's own spelling is kept in spec_names, so the panel shows it with the international
name beside it. Everything else stays unresolved, with the reason in plain words.
"""
if __name__ == '__main__':  # before the imports: these need packages the check may not have
    from published import base_step
    base_step(__file__)
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline" / "src"))
import main_grapes_eu as m  # noqa: E402

FIRST_PASS = "no exact match to a VIVC prime name in the atlas grape list"


def main():
    linked = already = kept = 0
    for f in sorted((ROOT / "data" / "regions").glob("*.json")):
        if f.name == "index.json":
            continue
        r = json.loads(f.read_text())
        g = r.get("grapes") or {}
        if not g.get("unresolved"):
            continue
        perm = g.setdefault("permitted", [])
        out, changed = [], False
        for u in g["unresolved"]:
            if not isinstance(u, dict) or u.get("why") != FIRST_PASS:
                out.append(u)
                continue
            name = re.sub(r"\bS\b\.?", "San", u["name"])
            ids = m.resolve(m.norm(name), name)
            on_list = ids & set(perm)
            if len(on_list) == 1:
                gid = next(iter(on_list)); already += 1
            elif len(ids) == 1:
                gid = next(iter(ids)); linked += 1
                perm.append(gid)
            else:
                out.append({"name": u["name"], "why": "fits more than one variety in VIVC" if ids else "not in VIVC"})
                kept += 1; changed = True
                continue
            g.setdefault("spec_names", {}).setdefault(gid, u["name"])
            changed = True
        if changed:
            g["unresolved"] = out
            f.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n")
    print(f"linked {linked} new; {already} were another name for a listed grape; {kept} left unresolved")


if __name__ == "__main__":
    main()
