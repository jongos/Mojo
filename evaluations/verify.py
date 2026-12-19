"""Check the original evaluation archive without rewriting its manifest."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
manifest = root / "sha256.json"
expected = json.loads(manifest.read_text(encoding="utf-8"))
actual = {
    path.name: hashlib.sha256(path.read_text(encoding="utf-8").encode()).hexdigest()
    for path in root.iterdir()
    if path.is_file() and path.suffix in {".md", ".json"} and path != manifest
}
errors = sorted(name for name in actual.keys() | expected.keys()
                if name not in actual or actual[name] != expected.get(name))
if errors:
    raise SystemExit("Missing, changed or unlisted files: " + ", ".join(errors))
print(f"Verified {len(actual)} evaluation artifacts.")
