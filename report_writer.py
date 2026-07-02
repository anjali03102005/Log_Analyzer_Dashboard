# report.py
# used for writing analysis report into a .txt text file
def write_report(file_name, total_lines, error_count, warning_count, error_log, warning_log):

    report_name = file_name.replace("logs/", "reports/").replace(".log", "_report.txt")

    with open(report_name, 'w') as report:

        # Header
        report.write("="*40 + "\n")
        report.write(f"REPORT: {file_name}\n")
        report.write("="*40 + "\n")
        report.write(f"Total lines: {total_lines}\n")
        report.write(f"Total errors: {error_count}\n")
        report.write(f"Total warnings: {warning_count}\n")
        report.write("\n")

        # Error details
        if error_count > 0:
            report.write("---ERROR DETAILS ---\n")
            for entry in error_log:
                report.write(f"{entry['date']} {entry['time']} -> {entry['message']}\n")
            report.write("\n")

        # Warning details
        if warning_count > 0:
            report.write("---WARNING DETAILS ---\n")
            for entry in warning_log:
                report.write(f"{entry['date']} {entry['time']} -> {entry['message']}\n")
            report.write("\n")

        # Severity
        report.write("---SEVERITY ---\n")
        if error_count == 0:
            report.write("System Healthy.\n")
        elif error_count <= 3:
            report.write("Minor Issues .Monitor closely.\n")
        elif error_count <= 6:
            report.write("Moderate Issues .Investigate soon.\n")
        else:
            report.write("Critical Issues .Immediate attention required.\n")
    print(f"Report Saved: {report_name}")
