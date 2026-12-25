"""Day 1 solutions. Try the exercises and hints first."""


def full_name(first, last):
    return f"{first} {last}"


def remaining_tests(total, executed):
    return total - executed


def next_number(text):
    return int(text) + 1


def build_url(host, port):
    return f"http://{host}:{port}"


def pass_percentage(passed, total):
    return round(passed / total * 100, 2)


def result_line(name, status, seconds):
    return f"{name}: {status} in {seconds}s"


def format_duration(total_seconds):
    minutes = total_seconds // 60
    seconds = total_seconds % 60
    return f"{minutes}m {seconds}s"


def average_time(first, second, third):
    # The brackets matter: without them only `third` is divided by 3.
    return round((first + second + third) / 3, 1)
