# SWYNEX TECHNOLOGIES
## DATA ANALYST INTERNSHIP – TASK 01
### Project: Clean Transaction Records

### 1. Project Objective
The objective of this project is to clean a fictional retail transaction dataset by identifying duplicate records, invalid dates and missing prices.

### 2. Tools Used
- Python 3
- Pandas library
- Visual Studio Code
- CSV and Excel files

### 3. Input Files
- retail-sales-raw.csv – Original transaction dataset containing 525 records.
- data-dictionary.xlsx – Description of dataset columns.
- validation-template.csv – Template for recording validation tests.

### 4. Data Cleaning Process
1. Loaded the original CSV file using Pandas.
2. Inspected the dataset using head(), tail(), shape(), columns and info().
3. Identified and removed 25 exact duplicate rows.
4. Converted date values into datetime format.
5. Identified 10 invalid dates.
6. Identified 8 records with missing unit prices.
7. Moved 17 unique affected records into a separate quarantine file.
8. Retained 483 valid records.
9. Standardized category labels by removing extra spaces and converting them to title case.
10. Calculated transaction_value using quantity × unit_price for non-returned transactions.
11. Saved the cleaned dataset and quality log.

### 5. Output Files
- retail-sales-clean.csv – Cleaned transaction records.
- quarantined-records.csv – Records with invalid dates or missing prices.
- quality-log.csv – Summary of data quality checks and actions.
- validation-template-completed.csv – Results of three validation tests.
- validate.py – Validation test program.

### 6. Validation Testing
Three validation cases were performed:

- T01: Normal input and row-count reconciliation.
- T02: Missing input file detection using FileNotFoundError.
- T03: Invalid date detection using strict date parsing.

All three tests passed based on the observed terminal results.

### 7. Assumptions and Limitations
- Exact duplicates are identified by comparing all columns.
- Only the first copy of an exact duplicate is retained.
- Dates must follow YYYY-MM-DD format.
- Records with missing unit prices are quarantined instead of estimating prices.
- Records with invalid dates are quarantined.
- Returned transactions have blank transaction_value.
- The original input file is not overwritten.
- The dataset is fictional practice data, not real customer data.

### 8. How to Run the Project
1. Install Python 3.
2. Install Pandas using:

   pip install pandas

3. Keep the input CSV and Python files in the same project folder.
4. Open the terminal in VS Code.
5. Run:

   python main.py

6. The cleaned CSV, quarantine CSV and quality log will be generated.

### 9. Conclusion
The project successfully cleaned the supplied retail transaction dataset. It removed exact duplicates, identified invalid and missing values, separated affected records, calculated transaction values and generated a quality log. Three validation tests were also completed successfully.