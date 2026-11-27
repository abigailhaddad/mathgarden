"""Copy the published files into dist/ for Cloudflare Pages.

An allow-list by file type: a new script, notebook, or config file added to the repo
stays off the live site unless it is one of these types.
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
DIST = ROOT / "dist"
TYPES = {'.css', '.csv', '.gif', '.html', '.ico', '.jpeg', '.jpg', '.js', '.json', '.pdf', '.png', '.svg', '.txt', '.webp', '.woff', '.woff2'}
INCLUDE = {'404.html', 'README.md'}       # published paths that aren't one of the types above
EXCLUDE = {}       # tracked files of an allowed type that stay off the site

shutil.rmtree(DIST, ignore_errors=True)
tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
published = []
for f in tracked:
    p = Path(f)
    if f in EXCLUDE or any(part.startswith(".") for part in p.parts):
        continue
    if f in INCLUDE or (True and p.suffix.lower() in TYPES):
        (DIST / p).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / p, DIST / p)
        published.append(f)
if not published:
    sys.exit("Nothing to publish")
print(f"dist/: {len(published)} files")
