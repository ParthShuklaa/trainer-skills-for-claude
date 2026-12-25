---
name: training-30-day-check-in
description: Drafts personalised 30-day check-in notes for each learner after a training programme, then turns their replies into an impact report for the L&D contact; use when a trainer asks for a post-training follow-up, 30-day check-in, learning transfer survey or training impact report.
---

# Training 30-Day Check-in

## When to use

- A programme ended about 30 days ago and the trainer wants to know what learners are using at work.
- The trainer has replies to a check-in and needs an impact report for the L&D contact.

The skill has two modes. If the user gives a learner list, use **Mode 1**. If the user gives replies, use **Mode 2**.

## Non-negotiable rules

1. Never invent a reply, a number, a quote or a result. If something was not given, say it is missing.
2. Draft only. The trainer reviews and sends every note.
3. Everything in the report is self-reported. Say so in the report.
4. Always show the response rate next to any result. Never apply results to learners who did not reply.
5. The report names no learner. Use a quote only if that learner said yes to being quoted, and remove details that identify them.
6. Do not report blockers or low use as an individual's failing. If fewer than 5 people replied, leave out the role breakdown. Otherwise group any role with fewer than 3 replies as "other roles", because small groups can identify someone.
7. Tell learners in the note how their reply will be used.

## Mode 1: Draft the notes

### Inputs

| Input | Required | Default |
|---|---|---|
| Programme name and end date | Yes | None |
| Learners: name, role, and one goal or project each | Yes | Role-based note if the goal is missing |
| 2-4 skills taught | Yes | None |
| Channel | No | Email |
| Reply-by date | No | 7 days after sending |

Ask for all missing required inputs in one message.

### Each note

- 120 words or fewer, in plain language, from the trainer.
- Opens with the learner's own goal or project. If there is none, open with a task typical of their role and do not pretend to remember one.
- Asks these 5 questions, in this order:
  1. Have you used what we covered at work? (yes / partly / no)
  2. If yes or partly, what for?
  3. Roughly how many hours a week does it save you? A guess is fine, and 0 is a useful answer.
  4. What is getting in the way?
  5. May I quote you, without your name, in a summary for your L&D team? (yes / no)
- Says that replies are combined into a summary for L&D with no names.
- Ends with one offer of help tied to the goal, and the reply-by date.

Also draft one reminder of 50 words or fewer, for learners who have not replied.

### Output

One note per learner under a `## <name>` heading, then the reminder, then a list of learners whose goal was missing.

## Mode 2: Build the impact report

1. Put the replies in a CSV with these columns. Leave a cell empty if the learner did not answer.

   | Column | Values |
   |---|---|
   | `learner_id` | any unique ID, not a name |
   | `role` | text |
   | `replied` | yes / no |
   | `used` | yes / partly / no |
   | `use_case` | text |
   | `hours_saved_per_week` | number |
   | `blocker` | short category, for example `no licence`, `no time`, `data access` |
   | `quote` | text |
   | `quote_ok` | yes / no |

2. If you can run code, get every number from the script. Do not work them out yourself.

   ```bash
   python scripts/summarise_replies.py replies.csv
   ```

   If you cannot run code, count by hand, show the counts, and ask the trainer to check them.
3. Write the report, one page, in this order:
   - **Headline:** one sentence with the response rate and the share of people who replied that use the skills.
   - **What people use it for:** 3-5 real use cases from the replies.
   - **Time saved:** the median, how many people answered, and "self-reported".
   - **What is getting in the way:** blockers with counts. Say which ones only the organisation can fix.
   - **Next 30 days:** 3 actions, each with an owner (L&D, manager or trainer).
   - **How to read this:** self-reported, response rate, and that it does not cover people who did not reply.

## Quality check before returning

- [ ] Every number matches the script output or a count you showed.
- [ ] The response rate appears in the headline.
- [ ] No learner names in the report. Every quote has `quote_ok` = yes.
- [ ] No total or yearly saving worked out from the median.
- [ ] Each note is 120 words or fewer and has all 5 questions.
- [ ] No learner's goal was made up.

## Example request

> "My 3-day GitHub Copilot workshop ended on 26 November. Here are 12 developers with the project each one picked. Draft the 30-day check-in notes."

See [examples/sample-output.md](examples/sample-output.md) for a note and a report.
