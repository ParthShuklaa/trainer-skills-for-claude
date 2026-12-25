# trainer-skills-for-claude

Claude skills for technical trainers. Each skill turns a short request ("build me a 60-minute lab on X") into a finished, runnable training asset.

## Skills

| Skill | What it does |
|---|---|
| [`lab-notebook-builder`](skills/lab-notebook-builder/SKILL.md) | Builds a complete, runnable Jupyter lab notebook: pinned setup, synthetic data, 3-6 steps with `assert` check cells, "Try it yourself" experiments and a wrap-up. No blanks or placeholders. |
| [`training-30-day-check-in`](skills/training-30-day-check-in/SKILL.md) | Drafts a personalised 30-day follow-up note for each learner, then turns the replies into a one-page impact report for L&D. A small script does the counting, and the report names no one. |

## Install

Copy a skill folder into your Claude skills directory.

**Windows (PowerShell)**

```powershell
Copy-Item -Recurse skills\lab-notebook-builder "$HOME\.claude\skills\"
Copy-Item -Recurse skills\training-30-day-check-in "$HOME\.claude\skills\"
```

**macOS / Linux**

```bash
cp -r skills/lab-notebook-builder skills/training-30-day-check-in ~/.claude/skills/
```

Start a new Claude Code session. The skill appears in the available skills list.

## Use

Ask in plain language, for example:

> "I'm running a 45-minute session on pandas groupby for freshers. Build a practice notebook for Colab."

The skill writes `lab-<topic-slug>.ipynb` and a short trainer note.

> "My 3-day Copilot workshop ended a month ago. Here are the 12 learners and the project each one picked. Draft the 30-day check-in notes."

Paste the replies back later and ask for the impact report.

## Example output

- [`lab-pandas-groupby.ipynb`](lab-pandas-groupby.ipynb): a 45-minute pandas `groupby` lab built by `lab-notebook-builder`. It runs top to bottom in a fresh kernel.
- [`skills/lab-notebook-builder/examples/sample-output-cells.md`](skills/lab-notebook-builder/examples/sample-output-cells.md): the first 4 cells of a linear-regression lab.
- [`skills/training-30-day-check-in/examples/sample-output.md`](skills/training-30-day-check-in/examples/sample-output.md): a check-in note and an impact report, built from fictional replies.

## Repo layout

```
skills/<skill-name>/SKILL.md      the skill
skills/<skill-name>/examples/     sample outputs
docs/SHIP-GUIDE.md                checklist for shipping a skill
docs/BUILD-LOG.md                 daily build notes
```

## License

[MIT](LICENSE)
