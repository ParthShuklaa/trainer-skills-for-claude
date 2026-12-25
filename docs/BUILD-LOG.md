# Build log

## 2026-11-26 — Project 2, Day 1

**Shipped:** repo scaffold (README, LICENSE, .gitignore, docs) and the `lab-notebook-builder` skill, installed to `~/.claude/skills/`. Test output: `lab-pandas-groupby.ipynb` (45-minute pandas `groupby` lab).

**Test result:** PASS after one fix.
- First run failed. The notebook pinned `pandas==2.2.2`, which has no wheel for Python 3.14, so `%pip install` failed and the setup cell raised `ModuleNotFoundError: No module named 'pandas'` in a clean environment.
- Fix: pinned `numpy==2.5.5 pandas==3.1.1`. Both have wheels for Python 3.12, 3.13 (Colab) and 3.14.
- Second run in a fresh virtual environment: all cells ran, Steps 1-4 passed, run time 52 s.

**Time taken:** about 1 hour (scaffold at 16:50, first commit at 17:52), plus the verification and fixes.

**Lesson:** a pinned version is only safe if it installs on the target Python. Check that wheels exist for that version, and test in a clean environment, because a failed `%pip install` falls back silently to whatever pandas is already installed.

## 2026-12-25: 30-day check-in skill

**Shipped:** the `training-30-day-check-in` skill with a reply-summary script, fictional sample replies and a sample note and report.

**Test result:** 5 unit tests pass, and the numbers in the sample report match the script output. Not yet tested: loading the skill in a new Claude Code session (section 3 of the ship guide).

**Lesson:** let a script do the counting. The report needs the response rate next to every result, because people who did not reply may not be using the skills.
