---
name: lab-notebook-builder
description: Builds a complete, runnable Jupyter lab notebook for a training session; use when a trainer asks for a lab, hands-on exercise, practice notebook or starter code.
---

# Lab Notebook Builder

## When to use

- A trainer asks for a lab, hands-on exercise or practice notebook for a session.
- A trainer wants starter code that participants can run, change and check.
- An existing lab has blanks or broken cells and needs to be rebuilt.

## Inputs to collect

| Input | Required | Default |
|---|---|---|
| Topic | Yes | None |
| Audience level | No | Mixed |
| Duration | No | 60 min |
| Stack | No | Python 3.11+ |
| Environment | No | Google Colab |
| Dataset | No | Synthetic, generated in the notebook |

Ask only for inputs that are missing, all in one message. If only the topic is missing, ask for it alone. Use the defaults for everything else and say which defaults you used.

## Non-negotiable rules

1. Every code cell contains complete, runnable code. Never use `___` blanks, `TODO`, `...` placeholders or "your code here".
2. Mark every value participants can change with a `# CHANGE ME:` comment. The comment says what the value does and gives a range to try. Example: `learning_rate = 0.01  # CHANGE ME: step size; try 0.001 to 0.1`
3. Use synthetic or public data only. Never use client names or client data.
4. Participants must be able to finish without a paid API key. If the lab calls an API, read the key from an environment variable and include a fallback path that runs without it.
5. Pin package versions (for example `pandas==2.2.2`). Set a random seed in the setup cell.

## Notebook structure

Build the notebook in this order:

1. **Title cell** (markdown): lab title, 3-5 measurable objectives ("By the end you can..."), and the time for each section. Section times must add up to the duration.
2. **Setup cell**: pinned installs, imports, random seed. The last line is `print("✅ Setup complete")`.
3. **Data cell**: generate the synthetic data or load the public dataset. Show its shape and first rows.
4. **Steps** (3-6 steps). Each step has three cells:
   - Markdown: what this step does and why it matters.
   - Code: the full working code for the step.
   - Check: one or more `assert` statements that confirm the result, then `print("✅ Step N passed")`.
5. **Try it yourself** (markdown + code): 3 experiments. Each one names a specific `# CHANGE ME:` value, says what to change it to, and says what to look for in the output.
6. **Wrap-up** (markdown):
   - Recap: one line per objective.
   - Common errors: a table with columns Error, Likely cause, Fix. Include at least 3 rows.
   - Next steps: 2-3 suggestions for further practice or reading.

## Output format

- If you can create files, write a `.ipynb` file named `lab-<topic-slug>.ipynb`. The slug is lowercase with hyphens, for example `lab-linear-regression.ipynb`.
- If you cannot create files, return the cells in order. Label each one `[Markdown]` or `[Code]`.
- In both cases, add a short trainer note after the notebook (5 lines or fewer):
  - total run time on the chosen environment
  - where participants usually get stuck
  - any setup the trainer must do before the session

## Quality check before returning

Check every item. Fix any failure before you return the notebook.

- [ ] No `___`, `TODO`, `...` placeholder or "your code here" anywhere.
- [ ] Every editable value has a `# CHANGE ME:` comment with a purpose and a range.
- [ ] No client names or client data.
- [ ] The lab runs to the end without a paid API key.
- [ ] All installs have pinned versions, and a random seed is set.
- [ ] The setup cell ends with `print("✅ Setup complete")`.
- [ ] Each step has a why cell, a code cell and a check cell with `assert` and `✅ Step N passed`.
- [ ] There are 3-6 steps.
- [ ] The 3 experiments each refer to a real `# CHANGE ME:` value.
- [ ] The wrap-up has a recap, a common-errors table and next steps.
- [ ] Section times add up to the stated duration.
- [ ] Cells run top to bottom in a fresh kernel with no errors.

## Example request

> "I'm running a 90-minute session on decision trees for business analysts who know a little Python. Can you build a practice notebook for Colab?"

Topic, level, duration and environment are given. Use the defaults for stack and dataset and do not ask follow-up questions. Build `lab-decision-trees.ipynb` with a synthetic customer-churn dataset.
