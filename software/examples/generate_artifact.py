from pathlib import Path
import json, sys
sys.path.insert(0, ".")
from software.runtime.runner import register_artifact, write_manifest

out = Path("generated/example.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text("Produced through a RealityOS SoftwareEntity using Python as the execution runtime.\n", encoding="utf-8")

record = register_artifact(
    str(out),
    "software:example-generator",
    "implementation:example-generator:python",
    "software:python",
    ["realityos:bootstrap"]
)
write_manifest(record, "generated/example.manifestation.json")
print(json.dumps(record, indent=2))
