"""Day 6 mini-project: a log analyser."""

from sample_log import LOG_LINES


# 1. Turn one log line into a dictionary.
#    parse_line("2026-01-05 10:00:01 INFO Server started") ->
#    {"date": "2026-01-05", "time": "10:00:01",
#     "level": "INFO", "message": "Server started"}
def parse_line(line):
    pass


# 2. Count the lines for each level. Use parse_line.
#    -> {"INFO": 3, "WARNING": 1, "ERROR": 2}
def count_levels(lines):
    pass


# 3. Return a list of the messages of all ERROR lines. Use parse_line.
def error_messages(lines):
    pass


# 4. Return a one-line summary. Use count_levels. Missing levels show 0.
#    -> "Total: 6 | INFO: 3 | WARNING: 1 | ERROR: 2"
def build_summary(lines):
    pass


def main():
    print(build_summary(LOG_LINES))


if __name__ == "__main__":
    main()
