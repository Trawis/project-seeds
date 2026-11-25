"""Build the PHP Seed core source pack with the Python standard library."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile
root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("--modules",default="none",help="Only 'none' is supported; use Project Plugins (project-plugins/php) for optional modules")
args=parser.parse_args()
if args.modules!="none": parser.error("Optional modules moved to Project Plugins (project-plugins/php)")
version=(root/"VERSION").read_text().strip()
if not re.fullmatch(r"\d+\.\d+\.\d+",version): raise SystemExit("Invalid version")
out=root/"dist"
out.mkdir(exist_ok=True)
archive=out/f"php-seed-v{version}-core.zip"
paths=[root/p for p in ("README.md","LICENSE","VERSION","CHANGELOG.md","SECURITY.md","docs/INTEGRATION.md","docs/INSTALLER-CONTRACT.md")]
paths.extend(p for p in (root/"auth").rglob("*") if p.is_file())
# Explicit source inventory: never archive local databases, sessions or generated dependencies.
paths.extend(root/p for p in ("templates/vanilla/README.md","templates/vanilla/.gitignore","templates/vanilla/setup.php","templates/vanilla/public/index.php","templates/vanilla/public/style.css","templates/laravel/README.md"))
with zipfile.ZipFile(archive,"w",zipfile.ZIP_DEFLATED) as z:
    for p in sorted(paths):
        if p.is_symlink(): raise SystemExit("Symlink not allowed")
        z.write(p,p.relative_to(root).as_posix())
    z.writestr("modules.json",json.dumps({"version":version,"modules":[],"composer":{}},indent=2)+"\n")
with zipfile.ZipFile(archive) as z:
    if z.testzip() is not None: raise SystemExit("Invalid ZIP")
archive.with_suffix(".zip.sha256").write_text(hashlib.sha256(archive.read_bytes()).hexdigest()+"  "+archive.name+"\n")
print(archive)
