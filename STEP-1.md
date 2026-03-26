# Step 1: Create CLI for Evidence Collector

**File to create:** `main.py`
**Estimated size:** ~200 lines

## Instructions

Write a Python script that implements a CLI for the Integration Contract Evidence Collector. The CLI should accept an integration identifier, time window or commit SHA(s), and a run id / trace locator. It should pull artifacts from existing systems where available (e.g., outputs from integration smoke runs, gap validator repo). BUDGET: ≤50 LOC, 1 file only.

## Verification

Run: `python3 main.py --help`
