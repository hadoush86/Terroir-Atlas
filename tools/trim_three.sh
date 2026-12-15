#!/usr/bin/env bash
# Lighter first load (12 Dec audit, item 12): build vendor/three/three.app.min.js, a copy of three.js r170 that holds
# only the parts the app and the vendor add-ons import. The names come from every `THREE.X` in app/*.js and every
# `import { ... } from 'three'` in vendor/three. Re-run after the app starts using a new three.js class.
# Needs esbuild (npm install --no-save esbuild@0.24 in any folder; set ESBUILD to its path).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
ESBUILD="${ESBUILD:-esbuild}"
TMP="$(mktemp -d)"
python3 - "$ROOT" "$TMP/entry.js" <<'PY'
import re, sys, glob, pathlib
root, out = pathlib.Path(sys.argv[1]), sys.argv[2]
names = set()
for f in glob.glob(str(root / "app/*.js")):
    names |= set(re.findall(r"THREE\.([A-Za-z_$][A-Za-z0-9_$]*)", open(f).read()))
for f in [root / "vendor/three/OrbitControls.js", *glob.glob(str(root / "vendor/three/lines/*.js"))]:
    for m in re.finditer(r"import\s*\{([^}]*)\}\s*from\s*'three'", open(f).read()):
        names |= {x.strip() for x in m.group(1).split(",") if x.strip()}
src = (root / "vendor/three/three.module.min.js").as_posix()
open(out, "w").write("export { " + ", ".join(sorted(names)) + " } from '" + src + "';\n")
print(f"{len(names)} three.js names used")
PY
"$ESBUILD" "$TMP/entry.js" --bundle --format=esm --minify --legal-comments=eof --outfile="$ROOT/vendor/three/three.app.min.js"
node "$ROOT/tests/three_trim.mjs"
rm -rf "$TMP"
