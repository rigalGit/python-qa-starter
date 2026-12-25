"""Day 3 solutions. Try the exercises and hints first."""


def sum_to(n):
    total = 0
    for number in range(1, n + 1):
        total += number
    return total


def count_failed(statuses):
    count = 0
    for status in statuses:
        if status == "FAIL":
            count += 1
    return count


def total_time(times):
    total = 0
    for seconds in times:
        total += seconds
    return total


def only_even(numbers):
    result = []
    for number in numbers:
        if number % 2 == 0:
            result.append(number)
    return result


def find_max(numbers):
    # Start from the first item, not 0, so negative numbers work.
    biggest = numbers[0]
    for number in numbers:
        if number > biggest:
            biggest = number
    return biggest


def first_failure(statuses):
    for index, status in enumerate(statuses):
        if status == "FAIL":
            return index
    # We get here only if the loop never found a failure.
    return -1


def factorial(n):
    result = 1
    for number in range(1, n + 1):
        result = result * number
    return result


def number_steps(steps):
    result = []
    for number, step in enumerate(steps, start=1):
        result.append(f"{number}. {step}")
    return result


def times_table(n):
    result = []
    for number in range(1, 11):
        result.append(f"{n} x {number} = {n * number}")
    return result


def triangle(rows):
    result = []
    for number in range(1, rows + 1):
        result.append("*" * number)
    return result
