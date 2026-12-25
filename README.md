# Python for QA Automation in 6 weeks

A hands-on course for a qa who knows SQL and Linux but does not have much hands on programming
experience. It ends with a Playwright + API + database test framework
on your own GitHub.

See [PLAN.md](PLAN.md) for the full plan. Phase 1 is ready; later phases are
added as you progress.

## Set up (once, about 30 minutes)

1. Install Python 3.10 or newer from <https://www.python.org/downloads/>.
   On Windows this installs the "Python install manager". Accept its
   defaults. If you chose the older "Windows installer" instead, tick the
   box that adds Python to PATH on its first screen.
   To check, open a new terminal and run `py --version` (Windows) or
   `python3 --version` (Mac). It should print `Python 3.` and a number.
2. Install VS Code from <https://code.visualstudio.com/>. Then add its
   **Python** extension: click the Extensions icon in the left bar (four
   small squares), type `Python` in the search box, and click **Install** on
   the one published by Microsoft.
3. Download or clone this repository and open the folder in VS Code.
4. Open **Terminal > New Terminal** and run the commands for your computer.

Windows (PowerShell):

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell says "running scripts is disabled on this system", click the
small arrow next to the **+** at the top right of the terminal panel, choose
**Command Prompt**, and run `.venv\Scripts\activate.bat` in that terminal.

Mac or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

You should now see `(.venv)` at the start of the terminal line. Activate it
again each time you open a new terminal.

## What is in each day

| File | Use |
|---|---|
| `lesson.md` | Read it and type every example yourself |
| `exercises_dayNN.py` | Write your answers here |
| `test_dayNN.py` | Checks your answers; do not edit |
| `hints.md` | Open after 15 minutes of being stuck |
| `solutions_dayNN.py` | Open only after your tests pass, or after using the hint and trying again |

Check your answers from the main folder:

```bash
python -m pytest phase-1/day-01
```

Everything fails at first. That is expected: your job is to turn each test
green.

How to read the result: start at the last line, such as `8 failed`. Then
find the lines that start with `E`. `E  assert None == 30` means your
function gave back `None` (nothing, because it has no `return` yet) and the
test expected `30`.

To check just one exercise, add part of its name:

```bash
python -m pytest phase-1/day-01 -k full_name
```

## Daily routine (5-6 hours)

| Time | Activity |
|---|---|
| 30 min | Pick two of yesterday's exercises, replace your answers with `pass`, write them again without looking, then run yesterday's tests |
| 1 h 15 min | Lesson: type, run and change every example |
| 2 h | Exercises |
| 45 min | Compare with the solutions and rewrite anything you did not understand |
| 30 min | Extra practice on CodingBat (see below) |
| 30 min | Say the interview answer aloud, write 3 lines on what you learned |

Extra practice: use <https://codingbat.com/python>. Each section matches
what you have learned so far:

- Day 1: skip this, or use Prompt 4 in [TUTOR_PROMPT.md](TUTOR_PROMPT.md)
- Days 2 and 3: Logic-1, then Logic-2
- Days 4 to 6: String-1 and List-1 (no loops), then Warmup-2, String-2 and
  List-2 (loops)

Take breaks. Study six days and rest on the seventh.

**Rule for AI tools:** use AI to explain and review, not to write the answers.
In an interview you will be coding alone. AI is optional, and any free or paid
chat works. [TUTOR_PROMPT.md](TUTOR_PROMPT.md) has ready prompts to copy.

## Progress

- [ ] Day 1: variables, types, print, functions
- [ ] Day 2: if / else
- [ ] Day 3: for loops
- [ ] Day 4: strings and lists
- [ ] Day 5: dictionaries
- [ ] Day 6: imports, main, log analyser, Phase 1 exam (pass mark 8/10)
