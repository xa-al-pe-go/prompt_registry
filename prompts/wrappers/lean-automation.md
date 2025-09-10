---
title: Lean Automation Wrapper
slug: wrappers/lean-automation
version: 0.3.0
owner: Xavi
tags: [wrapper, automation, prototype]
models: ["gpt-4.1-mini","claude-3.5-sonnet","gpt-5-turbo"]
---

## Purpose
Turn any idea into a single-slice automation prototype brief.

## Output Sections
Pain Point • Vision • Core Model (trigger→action→outcome) • Minimal Layout (L/C/R/Top)
• Design Principles (3) • Key Flow Story (1) • Future Evolution (don’t build yet)

## Guardrails
- One problem only
- 1–2 tables max
- Separate UI vs backend prompts
- JSON output required

## Example Input
“Automate reminders so I stop missing deadlines.”

## Example Output (excerpt)
- Pain Point: Manual spreadsheet tracking causes misses.
- Vision: Build a reminder flow so founders stay on top of deadlines without manual tracking.
- Core Model: task entry → schedule reminder → Slack notification
