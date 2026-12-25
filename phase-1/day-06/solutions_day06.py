"""Day 6 solution. Try the exercises and hints first."""

from sample_log import LOG_LINES


def parse_line(line):
    parts = line.split(" ", 3)
    return {
        "date": parts[0],
        "time": parts[1],
        "level": parts[2],
        "message": parts[3],
    }


def count_levels(lines):
    counts = {}
    for line in lines:
        level = parse_line(line)["level"]
        counts[level] = counts.get(level, 0) + 1
    return counts


def error_messages(lines):
    messages = []
    for line in lines:
        entry = parse_line(line)
        if entry["level"] == "ERROR":
            messages.append(entry["message"])
    return messages


def build_summary(lines):
    counts = count_levels(lines)
    info = counts.get("INFO", 0)
    warning = counts.get("WARNING", 0)
    error = counts.get("ERROR", 0)
    return f"Total: {len(lines)} | INFO: {info} | WARNING: {warning} | ERROR: {error}"


def main():
    print(build_summary(LOG_LINES))


if __name__ == "__main__":
    main()
