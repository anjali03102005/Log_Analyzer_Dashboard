# analyzer.py
# Responsible for: reading a log file and detecting errors/warnings

from parser import parse_line

def analyze_log_file(file_name):
    error_count   = 0
    warning_count = 0
    total_lines   = 0
    error_log     = []
    warning_log   = []

    try:
        with open(file_name, "r") as file:
            for line in file:
                line = line.strip()

                if line == "":
                    continue

                total_lines += 1
                result = parse_line(line)

                if result is None:
                    continue   # skip malformed lines

                date, time, level, message = result

                if level == "ERROR":
                    error_count += 1
                    error_log.append({
                        "date"    : date,
                        "time"    : time,
                        "level"   : level,
                        "message" : message
                    })

                elif level == "WARNING":
                    warning_count += 1
                    warning_log.append({
                        "date"    : date,
                        "time"    : time,
                        "level"   : level,
                        "message" : message
                    })

    except FileNotFoundError:
        print(f"⚠️ File not found: {file_name}")
        return 0, 0, 0, [], []

    return total_lines, error_count, warning_count, error_log, warning_log