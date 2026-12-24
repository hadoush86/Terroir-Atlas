"""Stops a step that would put older text back on published pages.

The steps that call base_step() write region, wine, sommelier or grape files from the material they were first made from.
Later passes corrected those files, so running such a step again undoes the corrections (tested on a copy, 24 Dec 2026).
The routine rebuild after a text change is build_curated.py, build_grape_guides.py and build_planted.py; those are safe,
and tests/rebuild_gate.py proves it before every deploy.

To run a stopped step on purpose: TERROIR_FULL_REBUILD=1 python3 pipeline/src/<step>.py
Then run every later step again, and accept each changed page by name with tools/accept_pages.py.
"""
import os, sys


def base_step(name):
    if os.environ.get('TERROIR_FULL_REBUILD') == '1':
        return
    sys.exit(f'{os.path.basename(name)} stopped, nothing was changed: run now, it would put older text back on published pages.\n'
             'The routine rebuild is build_curated.py, build_grape_guides.py and build_planted.py. See pipeline/src/published.py.')
