# CTRI registry analysis

Registration timing and outcome completeness of Indian trials on the Clinical Trials Registry-India
(CTRI), registered 2021-2025, random sample of 400. Poster project for the ISCR conference.

## Contents
- `CTRI_Data_Extraction_FINAL_with_sample.xlsx` - extraction template (put your copy here)
- `scripts/01_probe.py` - saves a few raw pages so the real scraper can be built correctly
- `scripts/` - scraper and sampling scripts will be added as the project proceeds

## Setup
    python -m venv .venv
    .venv\Scripts\activate        (Windows)   |   source .venv/bin/activate   (Mac/Linux)
    pip install -r requirements.txt

## Data-use note
CTRI is a public registry. Requests are rate-limited (5 s pause) and capped at the 400 sampled records.
Check CTRI's terms of use before large-scale collection.
