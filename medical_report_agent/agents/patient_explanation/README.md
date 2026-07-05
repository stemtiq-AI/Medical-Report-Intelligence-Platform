# Patient Explanation Agent

**Role:** Converts structured lab values + retrieved background info into
plain-language explanations, a comparison against the patient's previous
report (trend direction), and a list of questions to bring to a doctor.

**Input:** current `values` list, optional `previous_values` list
**Output:**
```json
{"explanations": ["Hemoglobin: 13.5 g/dL — NORMAL. ..."],
 "trend_notes": ["Glucose increased from 92 to 108."],
 "doctor_questions": ["What could be causing my high Glucose, and should I retest?"],
 "disclaimer": "This is general educational information, not a medical diagnosis..."}
```

**Hard guardrail:** this agent explains what a value *is* and what it *can
relate to* in general — it never states or implies a diagnosis for this
specific patient. Every output carries the disclaimer. This is a design
requirement, not a toggle.

**File:** `patient_explanation.py` (uses Knowledge Retrieval Agent)
