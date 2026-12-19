---
name: token-saver
description: Explain Claude Code usage (context %, 5-hour and 7-day plan %, resets) and advise model routing to save tokens. Use when the user asks about usage limits, token saving, status line setup, or which model to use for a task.
---

# Token Saver

Help the user read their Claude Code usage and route work to the cheapest model that can do it well.

## The three numbers

- **Context %** (`context_window.used_percentage`): how full the current session context is. At 85%+ suggest `/compact` or a new session before quality drops.
- **5-hour %** (`rate_limits.five_hour.used_percentage`): short rolling plan window, with `resets_at`. At 80%+ slow down: Haiku/Sonnet, save Opus.
- **7-day %** (`rate_limits.seven_day.used_percentage`): weekly plan ceiling, with `resets_at`. At 80%+ protect the week: mechanical work to Haiku, code to Sonnet, Opus only for architecture, security and hard debugging.

## Routing advice

- Search, classify, rename, format, read logs: Haiku.
- Implement, fix, review ordinary code: Sonnet.
- Architecture, security, hard debugging, ambiguous trade-offs: Opus.
- If a cheaper model gets stuck, escalate one level instead of retrying forever.

## Caveats to state honestly

- Plan percentages appear only for Pro/Max/Ultra subscribers, after the first reply of a session.
- API-key users have no 5-hour/7-day windows: they pay per token, so talk about cost, not plan %.
- Team/Enterprise seats may not expose `rate_limits` to the status line.
- claude.ai and Claude Desktop draw from the same subscription allowance; the status line refreshes on the next Claude Code reply.
- Context % counts input tokens of the last call; it is a gauge, not a bill.

## Status line setup

The plugin ships `scripts/statusline.py` (Python 3, standard library only, reads stdin, no network, no writes). Point Claude Code `statusLine` at it; see README for the exact settings snippet in English and Italian.
