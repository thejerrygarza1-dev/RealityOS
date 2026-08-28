from pathlib import Path
import hashlib, json, time

def sha256_file(path):
    h = hashlib.sha256()
    with open(path,"rb") as f:
        for chunk in iter(lambda:f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def register_artifact(path, produced_by, implemented_by, executed_in, derived_from=None):
    p = Path(path)
    return {
        "id":f"manifestation:{p.name}:{sha256_file(p)[:12]}",
        "kind":"Manifestation",
        "path":str(p),
        "produced_by":produced_by,
        "implemented_by":implemented_by,
        "executed_in":executed_in,
        "derived_from":list(derived_from or []),
        "sha256":sha256_file(p),
        "created_unix":time.time()
    }

def write_manifest(record, output_path):
    Path(output_path).write_text(json.dumps(record, indent=2), encoding="utf-8")
