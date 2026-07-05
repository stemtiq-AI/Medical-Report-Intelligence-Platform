# Knowledge Retrieval Agent

**Role:** Given a lab test name, retrieves plain-language background
information (what it measures, what high/low values can relate to) to feed
the Patient Explanation Agent.

**Input:** `test_name: str`
**Output:**
```json
{"found": true, "unit": "g/dL", "normal_low": 13.0, "normal_high": 17.0,
 "high_meaning": "...", "low_meaning": "..."}
```

**Prototype scope:** local JSON knowledge base (`data/knowledge_base.json`)
covering common tests (Hemoglobin, WBC, Glucose, Cholesterol, Creatinine,
TSH). Swap in a real medical knowledge API or vector search over trusted
sources (e.g. MedlinePlus, NIH) here for broader coverage.

**File:** `knowledge_retrieval.py`

Retrieval only — this agent states general background info, never a
judgment about *this patient's* condition. That's the line kept strict
throughout the whole pipeline.
