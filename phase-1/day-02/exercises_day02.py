"""Day 2 exercises. Replace each `pass` with your own code."""


# 1. Return True if the status code is 200, otherwise False.
def is_ok(status_code):
    pass


# 2. Return True if the number is even, otherwise False.
def is_even(number):
    pass


# 3. Return the bigger of two numbers. Do not use max().
def bigger(a, b):
    pass


# 4. Return the biggest of three numbers. Do not use max().
def biggest_of_three(a, b, c):
    pass


# 5. Return the type of an HTTP status code:
#    200-299 "success", 300-399 "redirect", 400-499 "client error",
#    500-599 "server error", anything else "unknown"
def status_type(code):
    pass


# 6. Return the bug severity:
#    100 or more users affected and no workaround -> "critical"
#    100 or more users affected with a workaround -> "major"
#    fewer than 100 users                         -> "minor"
def severity(users_affected, has_workaround):
    pass


# 7. Return True only if there are no critical bugs and the pass rate is
#    95 or more.
def can_release(critical_bugs, pass_rate):
    pass


# 8. Check a login form:
#    empty username -> "Username is required"
#    empty password -> "Password is required"
#    otherwise      -> "OK"
#    If both are empty, report the username first.
def login_message(username, password):
    pass


# 9. FizzBuzz, a classic interview question:
#    divisible by 3 and 5 -> "FizzBuzz"
#    divisible by 3       -> "Fizz"
#    divisible by 5       -> "Buzz"
#    otherwise            -> the number as text, for example "7"
def fizzbuzz(number):
    pass
