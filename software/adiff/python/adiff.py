from dataclasses import dataclass
from typing import Any, Dict, Iterable, List
import json

RESULT_CLASSES = ("preserved","transformed","emergent","removed","conditional","unique","uncertain")

@dataclass
class Observation:
    level: str
    feature: str
    value: Any = None
    confidence: float | None = None
    provenance: Dict[str, Any] | None = None

def _index(observations: Iterable[Observation]):
    out = {}
    for obs in observations:
        out.setdefault((obs.level, obs.feature), []).append(obs)
    return out

def adiff(specimens: Dict[str, List[Observation]]) -> Dict[str, Any]:
    if not specimens:
        return {k: [] for k in RESULT_CLASSES} | {"abstraction_boundaries":[]}
    ids = list(specimens)
    indexed = {sid:_index(obs) for sid,obs in specimens.items()}
    keys = set()
    for idx in indexed.values():
        keys.update(idx.keys())
    result = {k: [] for k in RESULT_CLASSES}
    result["abstraction_boundaries"] = []
    for key in sorted(keys):
        present = [sid for sid in ids if key in indexed[sid]]
        values = {sid:[o.value for o in indexed[sid][key]] for sid in present}
        record = {"level":key[0],"feature":key[1],"present_in":present,
                  "missing_from":[sid for sid in ids if sid not in present],"values":values}
        if len(present) == len(ids):
            normalized = [json.dumps(values[sid], sort_keys=True, default=str) for sid in ids]
            result["preserved" if len(set(normalized)) == 1 else "transformed"].append(record)
        elif len(present) == 1:
            result["unique"].append(record)
        else:
            result["conditional"].append(record)
    return result
