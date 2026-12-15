
# SWYNEX Technologies – Data Engineering Internship
## Task 2: Build Incremental ETL

### Project Overview
This project implements a simulated retail incremental ETL pipeline using Python and Pandas in Google Colab.

### Input Data
- practice-data.csv – Original retail order data.
- data-dictionary.csv – Description of input fields.
- synthetic-incremental-batch.csv – Three synthetic incremental records.

### ETL Workflow
1. Load the original CSV data.
2. Convert updated_at into a UTC timestamp.
3. Create the initial orders_current.csv output.
4. Save the initial watermark in etl_state.json.
5. Create a synthetic incremental batch.
6. Filter records newer than the saved watermark.
7. Upsert records using order_id.
8. Save the updated output and watermark.

### Validation Results

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal incremental input | PASS |
| T02 | Missing input file | PASS |
| T03 | Negative amount constraint | PASS |

### Final Output
- orders_current.csv – 161 processed order records.
- etl_state.json – Latest processed watermark.
- validation-results.csv – Validation test results.

### Tools Used
- Python
- Pandas
- Google Colab

### Assumptions and Limitations
- The project uses fictional practice data and synthetic incremental records.
- order_id is treated as the unique order key.
- Records are processed when updated_at is greater than the saved watermark.
- This is a learning demonstration and is not connected to a production database.

### Author
Data Engineering Intern
SWYNEX Technologies
