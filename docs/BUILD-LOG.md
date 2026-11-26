# Build log

## 2026-11-26 — Project 2, Day 1

**Shipped:** repo scaffold (README, LICENSE, .gitignore, docs) and the `lab-notebook-builder` skill, installed to `~/.claude/skills/`. Test output: `lab-pandas-groupby.ipynb` (45-minute pandas `groupby` lab).

**Test result:** PASS after one fix.
- First run failed. The notebook pinned `pandas==2.2.2`, which has no wheel for Python 3.14, so `%pip install` failed and the setup cell raised `ModuleNotFoundError: No module named 'pandas'` in a clean environment.
- Fix: pinned `numpy==2.5.5 pandas==3.1.1`. Both have wheels for Python 3.12, 3.13 (Colab) and 3.14.
- Second run in a fresh virtual environment: all cells ran, Steps 1-4 passed, run time 52 s.

**Time taken:** about 1 hour (scaffold at 16:50, first commit at 17:52), plus the verification and fixes.

**Lesson:** a pinned version is only safe if it installs on the target Python. Check that wheels exist for that version, and test in a clean environment, because a failed `%pip install` falls back silently to whatever pandas is already installed.
