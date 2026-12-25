# Day 2: Making decisions with if / else

**Goal:** make code choose between different actions.

## 1. Comparisons give True or False

```python
status_code = 200
print(status_code == 200)
print(status_code != 200)
print(status_code >= 400)
```

```text
True
False
False
```

One `=` stores a value. Two `==` compare values. In SQL one `=` does both
jobs, so this is an easy slip.

## 2. if, elif, else

It works like SQL's `CASE WHEN ... THEN ... ELSE`: Python checks from the top
and runs only the **first** match.

```python
pass_rate = 85

if pass_rate >= 95:
    print("Release")
elif pass_rate >= 80:
    print("Review the failures")
else:
    print("Stop")
```

```text
Review the failures
```

Order matters. If the `>= 80` check came first, a pass rate of 99 would match
it and never reach the `>= 95` check.

## 3. and, or, not

```python
critical_bugs = 0
approved = True

print(critical_bugs == 0 and approved)
print(critical_bugs > 5 or approved)
print(not approved)
```

```text
True
True
False
```

- `and`: both sides must be true
- `or`: at least one side must be true
- `not`: reverses the answer

For a range you can write `200 <= code <= 299`, like SQL's `BETWEEN`.

## 4. return inside if

A function stops at the first `return` it reaches.

```python
def check_age(age):
    if age < 0:
        return "invalid"
    if age < 18:
        return "minor"
    return "adult"

print(check_age(-1))
print(check_age(10))
print(check_age(30))
```

```text
invalid
minor
adult
```

This style is easy to read: deal with special cases first, then the normal one.

## 5. Returning a comparison

A comparison is already `True` or `False`, so you can return it directly.

```python
def is_slow(seconds):
    return seconds > 3

print(is_slow(5))
print(is_slow(1))
```

```text
True
False
```

## 6. Empty values count as False

```python
username = ""
if not username:
    print("Username is missing")
```

```text
Username is missing
```

`""`, `0`, `None` and an empty list all count as False.

## 7. Checking for None

```python
result = None
print(result is None)
print(result == 0)
```

```text
True
False
```

Use `is` only to check for `None`. Use `==` for everything else. `None` means
"no value", which is not the same as 0.

## Common mistakes

- Writing `if x = 5:` instead of `if x == 5:`
- Forgetting the `:` at the end of `if`, `elif` or `else`
- Writing `if code == 200 or 201:`. Write `if code == 200 or code == 201:`

## Exercises

`python -m pytest phase-1/day-02`

You already know boundary value testing. Use it here: when a rule says
"90 or more", try 89, 90 and 91.

## Interview question

**What is the difference between `==` and `is`?**

> `==` checks whether two values are equal. `is` checks whether they are the
> same object in memory. I use `==` for values, and `is` mainly for None, as
> in `if result is None`.

## Done when

- [ ] All 9 tests pass
- [ ] You can write FizzBuzz from a blank file in 5 minutes
- [ ] You can explain why the order of `elif` checks matters
