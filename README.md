# Smart Timetable Conflict Solver

By Abdul Rafay Khan, Computer Engineering student, COMSATS University Islamabad, Abbottabad Campus.

## The problem
Students clash classes, labs and society meetings and only notice the overlap later.

## How it works
Backtracking constraint solver: place events into day/time slots avoiding overlaps and unavailable slots; reports unsolvable honestly.

## How to run
```bash
python3 timetable.py
python3 test_timetable.py
```
Python 3, standard library only.

## Test proof
The test suite was run 10 times in a loop during packaging; see the shared
PROOF-LOG in the ai-projects-10 pack for the 10/10 pass record and demo output.

## Limitations (honest scope)
Small instances (student week); not a university-wide scheduler.
