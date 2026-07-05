# Medical Parser Agent

**Role:** Converts raw OCR text into structured data: lab test values
(name/value/unit/reference range/flag) for blood/MRI reports, or medicine
entries (name/dosage/frequency) for prescriptions.

**Input:** raw text from OCR Agent
**Output:**
```json
{"test_name": "Hemoglobin", "value": 13.5, "unit": "g/dL", "ref_low": 13.0, "ref_high": 17.0, "flag": "normal"}
```
or
```json
{"name": "Metformin", "dosage": "500mg", "frequency": "2x/day"}
```

**Modes**
- `MED_MOCK=1` (default): regex over common `Name Value Unit (low-high)`
  and `Medicine Dose frequency` line formats.
- `MED_MOCK=0`: LLM extraction for messier/varied real-world report formats.

**File:** `medical_parser.py`

Flags (`low`/`normal`/`high`) are computed directly from the reference range
in the report itself — this agent never applies outside medical judgment.
