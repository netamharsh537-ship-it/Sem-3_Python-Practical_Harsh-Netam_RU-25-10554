# Python Programming Practical

| | |
|---|---|
| **Name** | Harsh Netam |
| **Roll Number** | RU-25-10554 |
| **Course** | Python Programming |

## Questions Attempted (2 per unit)

| Unit | Topic | Q# | Program | File |
|------|-------|----|---------|------|
| 1 | Fundamentals, Strings & Tuples | 1.1 | Menu-Driven Number Theory & Pattern Suite | `Unit_1/q1_1_number_suite.py` |
| 1 | | 1.2 | Text Forensics & Password Policy Auditor | `Unit_1/q1_2_text_forensics.py` |
| 2 | Collections, Modules & Functions | 2.1 | Modular Retail Inventory & Billing System | `Unit_2/q2_1_retail_billing.py`, `Unit_2/billing_utils.py` |
| 2 | | 2.2 | Functional Data Pipeline & Recursive Toolkit | `Unit_2/q2_2_functional_toolkit.py` |
| 3 | Object-Oriented Programming | 3.1 | Multi-Account Banking Application | `Unit_3/q3_1_banking.py` |
| 3 | | 3.2 | University Employee & Payroll System | `Unit_3/q3_2_payroll.py` |
| 4 | File Handling & NumPy Intro | 4.1 | Multi-File Log Analyzer & Report Generator | `Unit_4/q4_1_log_analyzer.py` |
| 4 | | 4.2 | Structured Data ETL Pipeline (CSV to JSON, XML, HTML) | `Unit_4/q4_2_csv_etl.py` |
| 5 | Pandas & Matplotlib | 5.2 | Multi-Chart Student Performance Report | `Unit_5/q5_2_student_charts.py` |
| 5 | | 5.3 | Executive Business Analytics Dashboard | `Unit_5/q5_3_dashboard.py` |

## Repository Structure

```
Python-Practical-Harsh-Netam-RU-25-10554/
├── README.md
├── Unit_1/   q1_1_number_suite.py, q1_2_text_forensics.py
├── Unit_2/   q2_1_retail_billing.py, billing_utils.py, q2_2_functional_toolkit.py
├── Unit_3/   q3_1_banking.py, q3_2_payroll.py
├── Unit_4/   q4_1_log_analyzer.py, q4_2_csv_etl.py
│             + server.log, report.txt, audit.txt, students.csv,
│               students_clean.json, students_clean.xml, students_report.html
└── Unit_5/   q5_2_student_charts.py, q5_3_dashboard.py
              + bar_subject_averages.png, pie_grade_distribution.png,
                hist_percentages.png, dashboard.png, student_results.csv, business_data.csv
```

## Requirements

- Python 3.8 or higher
- Units 1-4 use only the standard library
- Unit 5 needs third-party packages:

```bash
pip install numpy pandas matplotlib
```

## How to Run

Open a terminal inside the unit folder and run the script:

```bash
cd Unit_1
python q1_1_number_suite.py
```

Notes:
- **Q2.1** must be run from inside `Unit_2/` so that `billing_utils.py` can be imported.
- **Q4.1, Q4.2, Q5.2, Q5.3** generate their own input and output files in their unit folder.
- **Q1.1, Q1.2, Q2.1, Q2.2, Q3.1** are interactive and ask for input in the console.
- **Q3.2** needs no input and prints the payroll report directly.
