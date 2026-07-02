# main.py
# Responsible for: running the complete log analyzer

from analyzer import analyze_log_file
from report_writer import write_report
from database import create_table, clear_table, insert_entries, fetch_all_entries

# ── All log files to process ──────────────
log_files = [
    "logs/app.log",
    "logs/server.log",
    "logs/database.log",
    "logs/big_test.log"
]

# ── Create database table ─────────────────
create_table()

# Clear old records before fresh scan
clear_table()

# ── Combined totals ───────────────────────
all_lines    = 0
all_errors   = 0
all_warnings = 0

print("=" * 40)
print("   LOG ANALYZER — STARTING")
print("=" * 40)

# ── Process each file ─────────────────────
for file_name in log_files:
    print(f"\nProcessing: {file_name}")

    lines, errors, warnings, error_log, warning_log = analyze_log_file(file_name)

    # Generate text report
    write_report(file_name, lines, errors, warnings, error_log, warning_log)

    # Store errors and warnings in SQLite database
    insert_entries(file_name, error_log, warning_log)

    # Add to combined totals
    all_lines    += lines
    all_errors   += errors
    all_warnings += warnings

# ── Combined summary ───────────────────────
print("\n" + "=" * 40)
print("   COMBINED SUMMARY")
print("=" * 40)
print(f"Files processed  : {len(log_files)}")
print(f"Total lines      : {all_lines}")
print(f"Total errors     : {all_errors}")
print(f"Total warnings   : {all_warnings}")

# ── Database summary ───────────────────────
stored_entries = fetch_all_entries()
print(f"Stored DB entries: {len(stored_entries)}")

if all_errors == 0:
    print("\nAll systems healthy!")
elif all_errors <= 5:
    print("\nMinor issues detected across files.")
elif all_errors <= 10:
    print("\nModerate issues. Investigate soon.")
else:
    print("\nCRITICAL. Immediate action required!")

print("\n" + "=" * 40)
print("   ANALYSIS COMPLETE")
print("=" * 40)