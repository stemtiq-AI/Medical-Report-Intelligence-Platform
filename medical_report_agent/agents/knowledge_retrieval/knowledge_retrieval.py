"""Knowledge Retrieval: looks up plain-language background info for a lab
test from a local knowledge base (stand-in for a real medical knowledge
API/vector search over trusted sources, e.g. MedlinePlus)."""
import json, os

KB_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data", "knowledge_base.json")

def _load_kb():
    with open(KB_PATH) as f:
        return json.load(f)

def lookup(test_name: str) -> dict:
    kb = _load_kb()
    entry = kb.get(test_name)
    if not entry:
        return {"found": False, "note": "No background info available for this test in the local knowledge base."}
    return {"found": True, **entry}
