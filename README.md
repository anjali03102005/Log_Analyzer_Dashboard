# Log Analyzer Dashboard

A Python-based log analysis tool that scans log files, detects errors and warnings, counts their occurrences, stores detected entries in a SQLite database, generates text reports, and displays the results through an interactive Streamlit dashboard.

This project is built using **Python file handling, parsing, SQLite DBMS, and Streamlit visualization**.

---

## Project Objective

The objective of this project is to analyze log files and identify important system issues such as errors and warnings.

The tool helps in:

- Reading small and large log files
- Parsing log lines into structured fields
- Detecting `ERROR` and `WARNING` entries
- Counting total lines, errors, and warnings
- Generating `.txt` summary reports
- Storing parsed error/warning entries in SQLite DBMS
- Displaying analysis results using a Streamlit dashboard

---

## Problem Statement

Analyze large log files to:

- Detect errors and warnings
- Count occurrences
- Generate reports

Concepts used:

- File handling
- Parsing
- DBMS

---

## Features

- Reads multiple `.log` files
- Supports large log file analysis using a 10,000-line test log
- Parses each log line into:
  - Date
  - Time
  - Log level
  - Message
- Detects and counts:
  - `ERROR`
  - `WARNING`
  - `INFO`
- Generates separate report files for each log file
- Stores detected errors and warnings in SQLite database
- Displays summary metrics in the dashboard
- Shows per-file breakdown
- Shows error and warning details in table format
- Provides visual analysis using:
  - Bar chart
  - Donut/Pie chart
  - Error timeline
- Handles missing files and malformed log lines safely

---

## Technology Stack

- Python 3.12
- Streamlit
- Plotly
- SQLite
- File Handling
- Rule-based Parsing

---

## Folder Structure

```text
Log_Analyzer/
│
├── analyzer.py
├── parser.py
├── main.py
├── dashboard.py
├── database.py
├── report_writer.py
├── generate_logs.py
├── README.md
├── requirements.txt
│
├── logs/
│   ├── app.log
│   ├── server.log
│   ├── database.log
│   └── big_test.log
│
└── reports/
    ├── app_report.txt
    ├── server_report.txt
    ├── database_report.txt
    └── big_test_report.txt
```

---

## File Description

### `parser.py`

Responsible for splitting one log line into separate parts:

- Date
- Time
- Level
- Message

### `analyzer.py`

Responsible for reading log files and detecting errors/warnings.

It returns:

- Total line count
- Error count
- Warning count
- Error log details
- Warning log details

### `main.py`

Runs the complete command-line version of the project.

It processes all log files, generates reports, stores entries in the database, and prints a combined summary.

### `dashboard.py`

Runs the Streamlit dashboard.

It displays:

- Summary metrics
- System status
- Visual charts
- Error details
- Warning details
- Per-file breakdown

### `database.py`

Handles SQLite DBMS operations.

It performs:

- Table creation
- Inserting error/warning entries
- Fetching stored log entries
- Clearing old records before a fresh scan

### `report_writer.py`

Generates `.txt` report files containing:

- Total lines
- Total errors
- Total warnings
- Error details
- Warning details
- Severity status

### `generate_logs.py`

Generates a large 10,000-line test log file for checking large-file processing.

---

## How It Works

The project follows this flow:

```text
Log File
   ↓
Read File
   ↓
Parse Each Line
   ↓
Detect ERROR / WARNING / INFO
   ↓
Count Occurrences
   ↓
Store ERROR and WARNING entries in SQLite DBMS
   ↓
Generate Text Reports
   ↓
Display Dashboard
```

---

## DBMS Integration

This project uses **SQLite** as the DBMS.

The database file is created as:

```text
logs.db
```

The table used is:

```text
log_entries
```

Stored fields:

- `id`
- `file`
- `date`
- `time`
- `level`
- `message`

Only detected `ERROR` and `WARNING` entries are stored in the database because the main focus of the project is issue detection.

Before each fresh scan, old database records are cleared to avoid duplicate entries.

---

## How to Run the Project

### 1. Install Requirements

```bash
pip install -r requirements.txt
```

If `requirements.txt` is not available, install manually:

```bash
pip install streamlit plotly
```

SQLite comes built-in with Python, so no separate installation is required.

---

### 2. Generate Large Test Log File

```bash
python generate_logs.py
```

This creates:

```text
logs/big_test.log
```

---

### 3. Run Command-Line Analyzer

```bash
python main.py
```

This will:

- Analyze all log files
- Generate `.txt` reports
- Store error/warning entries in SQLite database
- Display combined summary in the terminal

---

### 4. Run Dashboard

```bash
streamlit run dashboard.py
```

Then open the local URL shown in the terminal, usually:

```text
http://localhost:8501
```

---

## Output

The project generates reports inside the `reports/` folder.

Example reports:

```text
app_report.txt
server_report.txt
database_report.txt
big_test_report.txt
```

Each report contains:

- Total lines
- Total errors
- Total warnings
- Error details
- Warning details
- Severity status

---

## Requirement Checklist

| Requirement | Status |
|---|---|
| Analyze large log files | Completed |
| Detect errors and warnings | Completed |
| Count occurrences | Completed |
| Generate reports | Completed |
| File handling | Completed |
| Parsing | Completed |
| DBMS using SQLite | Completed |
| Dashboard visualization | Completed |

---

## Testing Summary

The project was tested using multiple log files, including a large 10,000-line log file.

The command-line output confirms that:

- Multiple files are processed
- Total lines are counted
- Errors and warnings are detected
- Reports are generated
- SQLite database entries are stored correctly

---

## Limitations

- The project currently uses rule-based detection and does not use AI/ML.
- The parser assumes a standard log format:
  ```text
  YYYY-MM-DD HH:MM:SS LEVEL message
  ```
- Only `ERROR` and `WARNING` entries are stored in the database.

---

## Future Enhancements

- Add support for more log formats
- Add search and filter options in the dashboard
- Export analysis as CSV/PDF
- Store all log levels in the database
- Add severity classification based on message type
- Add authentication for dashboard access
- Add real-time log monitoring

---

## Conclusion

This project successfully implements a log analysis system using Python.

It fulfills the required concepts of file handling, parsing, DBMS integration, error/warning detection, occurrence counting, report generation, and dashboard-based visualization.

---

## Authors

- Swarananjali
- Nandini