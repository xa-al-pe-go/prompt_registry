# Task Reminder – Contract (DB/API)

## Tables
- `tasks(id uuid pk, title text, due_at timestamptz, created_at timestamptz default now())`

## Endpoints
- `POST /api/tasks` — create task
- `POST /api/schedule-reminder` — schedule a reminder (side-effect queue/job)

## Notes
- Apply RLS after prototype validation.
- Do not modify existing columns without a migration.
