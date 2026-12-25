# Day 6: Imports, main and your first tool

**Goal:** split code across files, build a small log analyser, and pass the
Phase 1 exam.

## 1. Why import?

`import` lets you use code from another file, so you do not write it twice.
There are three sources:

1. **Standard library:** comes with Python, such as `datetime` and `json`
2. **Installed packages:** added with pip, such as `pytest`
3. **Your own files**

```python
import math
from datetime import date

print(math.ceil(4.1))
print(date(2026, 1, 5).year)
```

```text
5
2026
```

`import math` means you write `math.ceil`. `from datetime import date` brings
in one name, so you write just `date`.

For your own file, use its name without `.py`. This folder has
`sample_log.py`, so `from sample_log import LOG_LINES` works.

## 2. if __name__ == "__main__"

Importing a file **runs** it. Without protection, importing your file for a
test would also run its print lines. This check prevents that:

```python
def greet():
    return "Hello"

def main():
    print(greet())

if __name__ == "__main__":
    main()
```

```text
Hello
```

- Run the file directly: `__name__` is `"__main__"`, so `main()` runs.
- Import the file: `__name__` is the file's name, so `main()` does not run.

**Try it:** add `print(__name__)` to a file. Run it, then import it from a
second file and run that one.

## 3. Mini-project: log analyser

You have checked logs by hand over PuTTY. Now write a tool that does it.

Open `exercises_day06.py` and complete the four functions in order. Then:

1. Test it: `python -m pytest phase-1/day-06/test_day06.py`
2. Run it: `python phase-1/day-06/exercises_day06.py`

When it works, you should see:

`Total: 6 | INFO: 3 | WARNING: 1 | ERROR: 2`

**Go further (optional):** count only errors that contain "timeout", or print
the most common error message.

## 4. Phase 1 exam

Take a break first. Then open `phase1_exam.py`.

- 90 minutes, 10 questions, no notes, no AI, no searching
- Run `python -m pytest phase-1/day-06/test_phase1_exam.py`
- **8 or more:** go to Phase 2
- **6 or 7:** redo the exercises for the topics you missed, then continue
- **5 or fewer:** repeat Days 3 to 5. This is normal, and worth the time.

## Interview question

**What does `if __name__ == "__main__"` do?**

> It checks whether the file is being run directly or imported. Code inside
> it runs only when the file is run directly. This lets me import the
> functions in my tests without running the whole script.

## Done when

- [ ] The log analyser runs and its 4 tests pass
- [ ] Exam score is 8 or more
- [ ] You can explain your log analyser aloud in one minute
