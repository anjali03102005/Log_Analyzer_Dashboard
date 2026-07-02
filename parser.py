# parser.py
# Responsible for: splitting one log line into its parts

def parse_line(line):
    try:
        parts   = line.split()
        date    = parts[0]
        time    = parts[1]
        level   = parts[2].strip(":")
        message = " ".join(parts[3:])
        return date, time, level, message
    except IndexError:
        return None    # line didn't have enough parts — skip it