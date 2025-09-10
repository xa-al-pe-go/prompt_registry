# Lean Automation Starter (Prompt Registry)

This repo is a minimal, model-agnostic **Prompt Registry** for rapid prototyping of automation opportunities
with tools like **Lovable, Magic Patterns, Bolt, Cursor, Wrap, and Supabase**.

## Quick Start
1) Open `/prompts/wrappers/lean-automation.md` — this is your meta-wrapper.
2) Take any idea and run the **Super‑Short Wrapper** below.
3) Save the structured output as a new use case in `/prompts/use-cases/<slug>/prompt.md`.
4) Keep front-end and back-end prompts in **separate runs**. Freeze DB contracts under `/schemas`.

### Super‑Short Wrapper (paste before any idea)
```
Reframe this idea as a lean automation prototype.
Output the sections: Pain Point, Vision (outcome), Core Model (trigger→action→outcome),
Minimal Layout (Left/Center/Right/Top), Design Principles (3 bullets), Key Flow Story (1),
Future Evolution (don’t build yet). One user problem only; 1–2 tables max; UI and backend changes are separate.
```

### Full Meta‑Wrapper
See `/prompts/wrappers/lean-automation.md`

## Repo Layout
- `/prompts/wrappers` — meta-prompts (wrappers)
- `/prompts/use-cases/<slug>` — each automation prototype
- `/schemas` — JSON output schemas & DB contracts
- `/templates` — handlebars/system templates
- `/config` — models, guardrails
- `/docs` — Mintlify-style docs
- `/logs` — run logs (jsonl)


## License
MIT (for this starter). Ship thin slices ✨
