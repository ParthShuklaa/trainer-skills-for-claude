# Ship guide

Run this checklist before you call a skill done. Every item must pass.

## 1. Repo

- [ ] `git status` shows a clean working tree.
- [ ] `git fetch` then `git status -sb` shows local `main` is not ahead of `origin/main`.
- [ ] `README.md`, `LICENSE`, `.gitignore`, `docs/SHIP-GUIDE.md` and `docs/BUILD-LOG.md` exist and are not empty.

## 2. Skill files

- [ ] `skills/<skill-name>/SKILL.md` exists.
- [ ] `SKILL.md` starts with YAML frontmatter that has `name: <skill-name>` and a `description:`.
- [ ] `skills/<skill-name>/examples/` has at least one sample output.

## 3. Install and load

- [ ] `$HOME/.claude/skills/<skill-name>/SKILL.md` exists and matches the repo copy byte for byte.
- [ ] In a new Claude Code session, the skill appears in the available skills list.

## 4. Test output

Generate one real output with the skill and check it.

- [ ] No `___`, `TODO` or "your code here" in any file, except lines that state the rule.
- [ ] Every step has a check cell with an `assert`.
- [ ] Editable values have `# CHANGE ME:` comments.
- [ ] Package versions are pinned, and the pinned versions have wheels for the target Python (for example Colab's Python version).
- [ ] The notebook runs in a fresh environment:

  ```bash
  jupyter nbconvert --to notebook --execute lab-<topic>.ipynb --output test-run.ipynb
  ```

  Delete `test-run.ipynb` afterwards. Run it in a clean virtual environment so a failed pinned install shows up as an error instead of falling back to a package you already have.

## 5. GitHub page

- [ ] `gh repo view --json description,repositoryTopics,url` shows a description and topics.

## 6. Build log

- [ ] `docs/BUILD-LOG.md` has today's entry: what shipped, test result, time taken, lesson.
