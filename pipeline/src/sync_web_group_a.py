"""Idempotent web sync step (Group A, ta-v10-434):
1. Syncs data/web/countries.json from master data/countries.json with register-drift gate.
2. Propagates national_tier (nt) into data/web/regions.json and search.json subtitles.
Safe to run again: idempotent.
"""
import pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build_web  # noqa: E402


if __name__ == "__main__":
    build_web.sync_web_countries()
    build_web.sync_web_nt()
