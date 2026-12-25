# Day 1: Variables, types, print and functions

**Goal:** store values, print them, and write a small function that returns
an answer.

Create a file called `practice.py` in this folder. Type each example into it
(do not copy-paste) and press the Run button in VS Code.

## 1. Variables and print

A variable is a name for a value. In Bash you write `count=5` and `$count`.
In Python there is no `$`, and spaces around `=` are fine.

```python
browser = "Chrome"
bugs = 5
print(browser)
print("Open bugs:", bugs)
bugs = bugs + 1
print("Open bugs:", bugs)
```

```text
Chrome
Open bugs: 5
Open bugs: 6
```

`bugs = bugs + 1` means: calculate the right side, then store it in `bugs`.
Lines starting with `#` are comments, and Python ignores them.

## 2. Data types

| Type | Meaning | Example | Similar SQL type |
|---|---|---|---|
| `str` | text | `"Login"` | VARCHAR |
| `int` | whole number | `42` | INTEGER |
| `float` | decimal number | `2.5` | DECIMAL |
| `bool` | true or false | `True` | BOOLEAN |
| `None` | no value | `None` | NULL |

```python
print(type("42"))
print(type(42))
print(int("42") + 1)
print("42" + "1")
print(str(42) + " tests")
```

```text
<class 'str'>
<class 'int'>
43
421
42 tests
```

Quotes make it text. `"42" + 1` is an error, because Python will not add text
to a number. Convert with `int()`, `float()` or `str()`.

## 3. Arithmetic

```python
print(7 / 2)
print(7 // 2)
print(7 % 2)
print(round(66.6666, 2))
```

```text
3.5
3
1
66.67
```

`/` always gives a decimal, `//` drops the decimal part, and `%` gives the
remainder.

## 4. f-strings

Put `f` before the quotes, then put variables inside `{}`.

```python
name = "Login"
seconds = 2.5
print(f"{name} finished in {seconds}s")
```

```text
Login finished in 2.5s
```

## 5. Functions

A function is a named block of code you can reuse, like a Bash function.
It takes inputs (parameters) and gives back an answer with `return`.

```python
def add_bugs(old, new):
    total = old + new
    return total

answer = add_bugs(10, 3)
print(answer)
print(add_bugs(1, 1))
```

```text
13
2
```

- `def` starts the function, and the line ends with `:`.
- The 4 spaces at the start show which lines are inside it. They are required.
- Defining a function does not run it. You run it by calling `add_bugs(10, 3)`.

**`return` is not `print`.** `print` only shows a value on screen. `return`
hands it back so other code, including a test, can use it. The exercises need
`return`.

## 6. Reading input

Try this one yourself. `input()` always gives you text.

`age = int(input("Your age: "))`

## Common mistakes

| Error | Usual cause |
|---|---|
| `NameError` | Spelling mistake, or variable not created yet |
| `SyntaxError` | Missing `:`, quote or bracket |
| `IndentationError` | Wrong spaces at the start of a line |
| `TypeError` | Mixing text and numbers |

Read an error from the **bottom line** first, then find the line number.

## Exercises

Open `exercises_day01.py`. `pass` means "do nothing". It is only a
placeholder. Replace each `pass` with your code, then run:

`python -m pytest phase-1/day-01`

## Interview question

**What is the difference between `print` and `return`?**

> `print` displays a value on the screen, mainly for a person to read.
> `return` sends a value back to the code that called the function, so it can
> be stored, tested or used again. A function without `return` gives `None`.

## Done when

- [ ] All 8 tests pass
- [ ] You can write a function from a blank file without looking
- [ ] You can explain why `"5" + "5"` is `"55"`
