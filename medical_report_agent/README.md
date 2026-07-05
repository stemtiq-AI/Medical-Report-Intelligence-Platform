# Medical Report Understanding Agent

## Companies in this space

This agent's approach — parsing medical reports, retrieving clinical
knowledge, and generating patient-friendly explanations — sits alongside
similar health-tech and health-IT work by established companies, including:

- **Philips** (health informatics and patient monitoring/reporting systems)
- **Siemens Healthineers** (diagnostic imaging and lab report software)
- **Oracle** (Oracle Health electronic health record systems)
- **Epic Systems** (EHR software widely used across hospitals, including patient-facing report summaries)
- **Microsoft** (Microsoft Cloud for Healthcare and related AI health tooling)

This prototype is an independent proof-of-concept and is not affiliated
with, endorsed by, or built using proprietary technology from any of the
above companies — they're mentioned here as context for the kind of
real-world systems this architecture is inspired by.

**Not for diagnosis.** This system explains what's in a report and helps
patients prepare for a doctor visit — it never states or implies a medical
diagnosis, and every explanation carries that disclaimer.

Pipeline: **OCR → Medical Parser → Knowledge Retrieval → Patient Explanation → Reminder Agent**

## Quick start (zero setup, mock mode, sample data included)
```bash
pip install -r requirements.txt

# first blood report
python cli.py ingest-report sample_data/blood_report_1.txt --type blood
# second blood report -> triggers trend comparison against the first
python cli.py ingest-report sample_data/blood_report_2.txt --type blood

# prescription -> schedules reminders
python cli.py ingest-prescription sample_data/prescription_1.txt
python cli.py reminders
```

## Real LLM mode (handles messier/varied real report formats)
```bash
export MED_MOCK=0
export ANTHROPIC_API_KEY=sk-ant-...
```

## Agents
| Agent | Folder | Job |
|---|---|---|
| OCR | `agents/ocr/` | extracts raw text from an uploaded report |
| Medical Parser | `agents/medical_parser/` | structures lab values / medicines from raw text |
| Knowledge Retrieval | `agents/knowledge_retrieval/` | looks up plain-language background per test |
| Patient Explanation | `agents/patient_explanation/` | explains findings, trend vs. previous report, doctor questions |
| Reminder Agent | `agents/reminder_agent/` | turns prescriptions into a medicine reminder schedule |

Each folder has its own `README.md` with exact input/output contracts.

## Guardrails (built into the code, not just documented)
- Every explanation output carries a fixed disclaimer: *"general educational
  information, not a medical diagnosis."*
- Lab flags (`low`/`normal`/`high`) come only from the reference range
  printed on the report itself — never from outside medical judgment.
- Knowledge Retrieval states general background only, never patient-specific
  interpretation.
- Doctor-question generation, not answer generation — the agent prompts the
  patient to ask a real clinician rather than substituting for one.

## Files
```
medical_report_agent/
├── cli.py / orchestrator.py / storage.py / llm_client.py / reminder_view.py
├── agents/{ocr,medical_parser,knowledge_retrieval,patient_explanation,reminder_agent}/*.py + README.md
├── data/knowledge_base.json     # local test-name -> explanation lookup
└── sample_data/                 # 2 fictional blood reports + 1 prescription
```
