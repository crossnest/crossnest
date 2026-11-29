"""Export the complete standalone CrossNest project with django-distill.

Run with: python scripts/export_static.py
This is intentionally separate from the Django development server and Git.
"""
from pathlib import Path
import os
import subprocess
import sys

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / 'export'

subprocess.run([
    sys.executable, str(BASE / 'manage.py'),
    'distill', 'generate',
    '--settings=config.settings_pages',
    '--output-directory', str(OUT),
    '--collectstatic',
], cwd=BASE, env=os.environ.copy(), check=True)
(OUT / '.nojekyll').touch(exist_ok=True)
assert (OUT / 'index.html').is_file(), 'Expected index.html not found in distill export'
print(f'CrossNest static export: {OUT}')
print('Copy this output into the separate crossnest.github.io Git repository.')
