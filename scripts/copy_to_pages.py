"""Copy ONLY distill-generated site files into an existing GitHub Pages clone.

Usage: python scripts/copy_to_pages.py ../crossnest.github.io
It never changes Git history or pushes to GitHub.
"""
from pathlib import Path
import shutil
import sys

SOURCE = Path(__file__).resolve().parent.parent / 'export'
if len(sys.argv) != 2:
    raise SystemExit('Usage: python scripts/copy_to_pages.py <existing-crossnest.github.io-clone>')
DEST = Path(sys.argv[1]).expanduser().resolve()
if not (DEST / '.git').exists():
    raise SystemExit('Destination must be an existing local Git repository; refusing to overwrite an arbitrary folder.')
if not (SOURCE / 'index.html').exists():
    raise SystemExit('Run python scripts/export_static.py first. No distill export is present.')
if SOURCE.resolve() == DEST:
    raise SystemExit('Source and destination may not be the same directory.')
# Replace only generated files. Preserve .git, .github, README, CNAME, LICENSE.
for path in DEST.glob('*.html'):
    path.unlink()
if (DEST / 'static').exists():
    shutil.rmtree(DEST / 'static')
for path in SOURCE.iterdir():
    if path.name in {'.git', '.github', 'README.md', 'CNAME', 'LICENSE'}:
        continue
    dest = DEST / path.name
    if path.is_dir():
        if dest.exists():shutil.rmtree(dest)
        shutil.copytree(path,dest)
    elif path.is_file():
        shutil.copy2(path,dest)
(DEST / '.nojekyll').touch(exist_ok=True)
print('Static CrossNest files copied to:', DEST)
print('Review with: git -C', DEST, 'status')
print('No commit or push performed.')
