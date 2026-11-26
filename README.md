# trainer-skills-for-claude

Claude skills for technical trainers. Each skill turns a short request ("build me a 60-minute lab on X") into a finished, runnable training asset.

## Skills

| Skill | What it does |
|---|---|
| [`lab-notebook-builder`](skills/lab-notebook-builder/SKILL.md) | Builds a complete, runnable Jupyter lab notebook: pinned setup, synthetic data, 3-6 steps with `assert` check cells, "Try it yourself" experiments and a wrap-up. No blanks or placeholders. |

## Install

Copy a skill folder into your Claude skills directory.

**Windows (PowerShell)**

```powershell
Copy-Item -Recurse skills\lab-notebook-builder "$HOME\.claude\skills\"
```

**macOS / Linux**

```bash
cp -r skills/lab-notebook-builder ~/.claude/skills/
```

Start a new Claude Code session. The skill appears in the available skills list.

## Use

Ask in plain language, for example:

> "I'm running a 45-minute session on pandas groupby for freshers. Build a practice notebook for Colab."

The skill writes `lab-<topic-slug>.ipynb` and a short trainer note.

## Example output

- [`lab-pandas-groupby.ipynb`](lab-pandas-groupby.ipynb): a 45-minute pandas `groupby` lab built by `lab-notebook-builder`. It runs top to bottom in a fresh kernel.
- [`skills/lab-notebook-builder/examples/sample-output-cells.md`](skills/lab-notebook-builder/examples/sample-output-cells.md): the first 4 cells of a linear-regression lab.

## Repo layout

```
skills/<skill-name>/SKILL.md      the skill
skills/<skill-name>/examples/     sample outputs
docs/SHIP-GUIDE.md                checklist for shipping a skill
docs/BUILD-LOG.md                 daily build notes
```

## License

[MIT](LICENSE)
