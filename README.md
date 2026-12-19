# Claude Token Saver — 60s Tech

**English** | [Italiano](README.it.md)

A free Claude Code plugin with a status-line dashboard: **model · context % · 5-hour plan % · 7-day plan % · reset times · routing advice**, always visible while you work.

```text
Opus · ctx 62% · 5h 24% (reset 20/12 21:00) · 7d 41% (reset 24/12 09:00) · mechanical->Haiku, code->Sonnet, Opus only hard calls
```

Three numbers, three risks: context almost full (compact), 5-hour window high (slow down), weekly ceiling high (protect Opus for hard calls).

## Install in one command

Requires Claude Code **v2.1.292 or later** for the one-command form:

```bash
claude plugin install claude-token-saver --marketplace 60stech/claude-token-saver
```

Older Claude Code versions: add the marketplace once, then install by plugin id:

```bash
claude plugin marketplace add 60stech/claude-token-saver
claude plugin install claude-token-saver@60stech
```

Update later with `claude plugin update claude-token-saver@60stech`. Remove with `claude plugin uninstall claude-token-saver@60stech` and delete the `statusLine` block below.

## Turn on the status line

A plugin cannot silently replace your status line: you opt in. Merge this into `~/.claude/settings.json` (all projects) or a project's `.claude/settings.json`, replacing the path with where this repo/plugin lives on your machine (see `settings.example.json`):

```json
{
  "statusLine": {
    "type": "command",
    "command": "python3 /path/to/claude-token-saver/scripts/statusline.py"
  }
}
```

Italian advice: append `--lang it`. Requires Python 3 (standard library only, no `jq`, no packages). The status line runs locally and does not consume tokens. Percentages appear after the first reply of a session; before that you may see `--`.

Test it without Claude Code:

```bash
python3 scripts/statusline.py --lang en < examples/sample-input.json
```

## How the advice works

- Context ≥ 85% → `/compact` or new session.
- 5-hour or 7-day ≥ 80% → Haiku/Sonnet, save Opus.
- On Opus below those thresholds → mechanical work to Haiku, code to Sonnet, Opus only for architecture, security and hard debugging.
- Otherwise → routing ok.

Pair it with [Claude Model Router](https://github.com/60stech/claude-model-router) to actually delegate Haiku/Sonnet/Opus subagents; Token Saver shows you *when* it matters.

## Honest caveats by plan

- **Pro / Max / Ultra:** `rate_limits.five_hour` and `rate_limits.seven_day` (used % + `resets_at`) are exposed to the status line, after the first API response of the session. A window can disappear right after it resets, until the next reply.
- **API key:** there are no 5-hour/7-day plan windows; you pay per token. The line shows model + context % and says so. Use `/cost` for session cost.
- **Team / Enterprise:** seats may not expose `rate_limits` to the status line; model + context % still work.
- **Shared quota:** claude.ai and Claude Desktop draw from the same subscription allowance; usage there shows up on the next Claude Code reply.
- **Context %** counts input tokens of the last call against the window: a gauge, not a bill. It can be `null` early in a session and right after `/compact`.

## What's inside

```text
.claude-plugin/plugin.json        plugin manifest (name, version 0.1.0)
.claude-plugin/marketplace.json   marketplace catalog listing this plugin
skills/token-saver/SKILL.md       usage explanation + routing advice rules
scripts/statusline.py             the status line (Python 3 stdlib, stdin only)
settings.example.json             statusLine snippet to merge (EN/IT comments)
examples/sample-input.json        sample status-line JSON for testing
LICENSE                           MIT
```

## Verify before installing (this plugin included)

Unlike a Markdown-only skill, this plugin ships **one executable script**. Treat that seriously:

1. **Read `scripts/statusline.py` first.** It reads the JSON Claude Code sends on stdin and prints one line. No network calls, no file writes, no environment/secret access, no subprocesses. If a future version adds any of that, re-check before updating.
2. **Check the manifests and skill** for tool requests, download-and-run instructions, requests for API keys/passwords/tokens, or instructions to send code/data outside. None are present in v0.1.0.
3. **Check the source:** public repo, commit history, releases, MIT license. Pin a release/tag for a fixed version.
4. **Install in a test project first**, back up existing `.claude` settings, never merge settings blindly; a project `statusLine` overrides your user one in that folder.
5. **Run the sample test above** and confirm the output matches the example before wiring it into settings.
6. **Keep human review:** a dashboard advises; it does not change your model or permissions by itself.

If anything in a plugin cannot be explained in plain words — what it does, which tools it needs, where data goes — do not install it.

## Sources

- Claude Code status line documentation (JSON fields: `model`, `context_window.used_percentage`, `rate_limits.five_hour` / `seven_day` with `used_percentage` and `resets_at`).
- Claude Code plugin/marketplace documentation (one-command install, marketplace catalog).
- More free guides and videos: https://60stech.it
