---
title: Task Reminder – Lean Automation Wrapper
slug: wrappers/task-reminder
version: 0.1.0
owner: Xavi
tags: [wrapper, automation, lean]
models: ["gpt-4.1-mini","claude-3.5-sonnet","gpt-5-turbo"]
schema: "/schemas/output-task-reminder.json"
---

## Overview
Transforms an idea into a single-slice automation prototype for task reminders.

## Inputs (Variables)
- `audience` (string)
- `constraints` (string[])
- `brand_rules` (optional)

## Output Contract
JSON matching `/schemas/output-task-reminder.json`.

## Example
**Input**: "Automate reminders for tasks."
**Output**: see `/prompts/use-cases/task-reminder/examples/001_output.json`.

## Guardrails
- One problem only
- 1–2 tables max
- Separate UI vs backend runs

## Changelog
- 0.1.0 — initial.
