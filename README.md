# Autonomous Insurance Claims Processing Agent (Lite)

## Overview

This project implements a lightweight, modular insurance claims processing agent designed to automate early-stage FNOL (First Notice of Loss) handling.

The system performs the following functions:

* Extracts structured fields from FNOL documents (TXT/PDF)
* Detects missing mandatory claim data
* Classifies claims based on predefined routing rules
* Routes claims to the appropriate processing workflow
* Provides transparent reasoning for each routing decision

The implementation is fully deterministic, explainable, and built exclusively using open-source libraries.

---

## Extracted Fields

### Policy Information

* Policy Number
* Policyholder Name
* Effective Dates

### Incident Information

* Incident Date
* Incident Time
* Location
* Description

### Involved Parties

* Claimant
* Third Parties
* Contact Details

### Asset Details

* Asset Type
* Asset ID
* Estimated Damage

### Other Mandatory Fields

* Claim Type
* Attachments
* Initial Estimate

---

## System Architecture

```
FNOL Document
    ↓
Text Extraction
    ↓
Field Extraction (Regex-based)
    ↓
Validation Engine
    ↓
Routing Engine
    ↓
Structured JSON Output
```

Each stage is modularized to ensure clarity, separation of concerns, and extensibility.

---

## Routing Logic (Evaluation Order)

Routing rules are evaluated in strict priority order:

1. If the description contains keywords such as
   **"fraud"**, **"inconsistent"**, or **"staged"**
   → **Investigation Flag**

2. If `claim_type == "injury"`
   → **Specialist Queue**

3. If any mandatory fields are missing
   → **Manual Review**

4. If `estimated_damage < 25,000`
   → **Fast-Track Processing**

5. All remaining cases
   → **Standard Processing**

This ordering ensures high-risk claims are prioritized before completeness checks.

---

## Output Format

Each processed FNOL returns a structured JSON response:

```json
{
  "extractedFields": {},
  "missingFields": [],
  "recommendedRoute": "",
  "reasoning": ""
}
```

This format ensures explainability and integration-readiness.

---

## Project Structure

```
insurance_claims_agent/
│
├── data/fnol_documents/
├── src/
│   ├── text_extractor.py
│   ├── field_extractor.py
│   ├── validator.py
│   └── router.py
│
├── main.py
├── app.py
├── requirements.txt
└── README.md
```

---

## Running the Project

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Environment

**Windows**

```bash
venv\Scripts\activate
```

**Mac / Linux**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Batch Processor

```bash
python main.py
```

Processes FNOL documents from `data/fnol_documents/` and prints structured outputs.

---

## Run API Version

```bash
uvicorn app:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

Upload a document and test routing interactively.

---

## Design Decisions

* Regex-based extraction for deterministic and explainable parsing
* Modular architecture separating extraction, validation, and routing
* Explicit routing rule priority to reflect operational risk handling
* No proprietary APIs or large language models used

---

## Notes

The original ACORD FNOL document provided was an unfilled template.
To demonstrate functionality and routing behavior, five realistic dummy FNOL documents were created. Each document triggers a different routing path to validate end-to-end logic.




