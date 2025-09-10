---
title: Task Reminder – Lean Automation
slug: use-cases/task-reminder
version: 0.1.0
owner: Xavi
wrapper: /prompts/wrappers/lean-automation.md
schema: /schemas/output-task-reminder.json
---

## Structured Prompt (fill variables then send to the LLM)
Please produce ONLY valid JSON per the schema at `/schemas/output-task-reminder.json`.

Idea: Automate task reminders without spreadsheets.

Return the following sections:
- Pain Point
- Vision (outcome)
- Core Model (trigger→action→outcome)
- Minimal Layout (Left/Center/Right/Top)
- Design Principles (3 bullets)
- Key Flow Story (1)
- Future Evolution (don’t build yet)

Guardrails:
- One user problem only
- 1–2 tables max
- UI and backend changes are separate runs
