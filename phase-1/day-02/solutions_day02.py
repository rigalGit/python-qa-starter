"""Day 2 solutions. Try the exercises and hints first."""


def is_ok(status_code):
    return status_code == 200


def is_even(number):
    return number % 2 == 0


def bigger(a, b):
    if a > b:
        return a
    return b


def biggest_of_three(a, b, c):
    biggest = a
    if b > biggest:
        biggest = b
    if c > biggest:
        biggest = c
    return biggest


def status_type(code):
    if 200 <= code <= 299:
        return "success"
    elif 300 <= code <= 399:
        return "redirect"
    elif 400 <= code <= 499:
        return "client error"
    elif 500 <= code <= 599:
        return "server error"
    return "unknown"


def severity(users_affected, has_workaround):
    if users_affected < 100:
        return "minor"
    if has_workaround:
        return "major"
    return "critical"


def can_release(critical_bugs, pass_rate):
    return critical_bugs == 0 and pass_rate >= 95


def login_message(username, password):
    if not username:
        return "Username is required"
    if not password:
        return "Password is required"
    return "OK"


def fizzbuzz(number):
    # Check "both" first, otherwise 15 would stop at "Fizz".
    if number % 3 == 0 and number % 5 == 0:
        return "FizzBuzz"
    if number % 3 == 0:
        return "Fizz"
    if number % 5 == 0:
        return "Buzz"
    return str(number)
