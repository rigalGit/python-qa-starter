# Day 3: Repeating work with for loops

**Goal:** go through many items and count, add, search or collect.

## 1. Loop over a list

A list holds many values in order. More on lists tomorrow.

```python
browsers = ["Chrome", "Firefox", "Edge"]
for browser in browsers:
    print(f"Testing on {browser}")
print("Finished")
```

```text
Testing on Chrome
Testing on Firefox
Testing on Edge
Finished
```

It is close to Bash's `for b in ...; do ... done`. Indented lines repeat. The
first line that is not indented runs once, after the loop.

## 2. range

```python
for number in range(1, 4):
    print(number)
```

```text
1
2
3
```

`range(1, 4)` stops **before** 4. `range(3)` gives 0, 1, 2.

## 3. The counter pattern

Most loop questions follow three steps: start a value before the loop, change
it inside, return it after. This is `SELECT COUNT(*) ... WHERE status='FAIL'`:

```python
statuses = ["PASS", "FAIL", "PASS", "FAIL"]
count = 0
for status in statuses:
    if status == "FAIL":
        count = count + 1
print(count)
```

```text
2
```

Follow it by hand on paper once. Interviewers often ask you to do this.

| status | count after this step |
|---|---|
| PASS | 0 |
| FAIL | 1 |
| PASS | 1 |
| FAIL | 2 |

`count += 1` is a shorter way to write `count = count + 1`.

## 4. The collector pattern

Start with an empty list and `append` what you want to keep.

```python
times = [1.2, 5.0, 0.8, 7.1]
slow = []
for seconds in times:
    if seconds > 3:
        slow.append(seconds)
print(slow)
```

```text
[5.0, 7.1]
```

## 5. The "best so far" pattern

```python
times = [4, 2, 9, 5]
shortest = times[0]
for seconds in times:
    if seconds < shortest:
        shortest = seconds
print(shortest)
```

```text
2
```

`times[0]` is the first item, because Python counts positions from 0. Start
from the first item and not from 0. Starting from 0 here would answer 0.

## 6. enumerate: position and value together

```python
steps = ["Open page", "Log in"]
for index, step in enumerate(steps):
    print(index, step)
for number, step in enumerate(steps, start=1):
    print(number, step)
```

```text
0 Open page
1 Log in
1 Open page
2 Log in
```

## 7. break and continue

`break` leaves the loop. `continue` skips to the next item.

```python
for status in ["PASS", "SKIP", "FAIL", "PASS"]:
    if status == "SKIP":
        continue
    print(status)
    if status == "FAIL":
        break
```

```text
PASS
FAIL
```

Inside a function, `return` also ends the loop at once.

## Common mistakes

- Putting `return` inside the loop by accident, so it stops after one item.
  This is the most common Day 3 bug. Check your indentation.
- Setting `count = 0` inside the loop, which resets it every time.
- Expecting `range(1, 5)` to include 5.

## Exercises

`python -m pytest phase-1/day-03`

## Interview question

**What is the difference between `break` and `continue`?**

> `break` ends the whole loop. `continue` skips only the current item and
> moves to the next one. For example, I would use `continue` to ignore skipped
> tests, and `break` to stop at the first critical failure.

## Done when

- [ ] All 10 tests pass
- [ ] You can write the counter, collector and "best so far" patterns from memory
- [ ] You can trace a loop on paper
