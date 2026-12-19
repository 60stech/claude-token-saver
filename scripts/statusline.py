#!/usr/bin/env python3
"""Claude Token Saver status line for Claude Code.

Reads the JSON Claude Code pipes on stdin and prints one line:
model, context %, 5-hour plan %, 7-day plan %, reset times, routing advice.

Safety: reads stdin only. No network, no file writes, no secrets, no tokens.
Missing fields (API key, Team/Enterprise, before first reply) are shown as --.
Usage: statusline.py [--lang en|it]
"""
import json
import sys
from datetime import datetime

LANG = "it" if "--lang" in sys.argv and sys.argv[sys.argv.index("--lang") + 1 : sys.argv.index("--lang") + 2] == ["it"] else "en"

T = {
    "en": {
        "ctx": "ctx", "reset": "reset",
        "compact": "context almost full: /compact or new session",
        "save_opus": "plan high: Haiku/Sonnet, save Opus",
        "opus_mech": "mechanical->Haiku, code->Sonnet, Opus only hard calls",
        "ok": "routing ok",
        "no_plan": "no plan % (API/Team or before first reply)",
    },
    "it": {
        "ctx": "contesto", "reset": "reset",
        "compact": "contesto quasi pieno: /compact o nuova sessione",
        "save_opus": "piano alto: Haiku/Sonnet, salva Opus",
        "opus_mech": "meccanico->Haiku, codice->Sonnet, Opus solo decisioni difficili",
        "ok": "routing ok",
        "no_plan": "niente % piano (API/Team o prima risposta)",
    },
}[LANG]


def pct(value):
    return "--" if value is None else f"{round(float(value))}%"


def reset(epoch):
    if not epoch:
        return ""
    try:
        return f" ({T['reset']} {datetime.fromtimestamp(float(epoch)).strftime('%d/%m %H:%M')})"
    except (ValueError, OverflowError, OSError):
        return ""


def main():
    try:
        data = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        data = {}

    model = (data.get("model") or {}).get("display_name") or (data.get("model") or {}).get("id") or "Claude"
    ctx = (data.get("context_window") or {}).get("used_percentage")
    limits = data.get("rate_limits") or {}
    five = limits.get("five_hour") or {}
    seven = limits.get("seven_day") or {}
    five_pct, seven_pct = five.get("used_percentage"), seven.get("used_percentage")

    parts = [model, f"{T['ctx']} {pct(ctx)}"]
    if five_pct is not None:
        parts.append(f"5h {pct(five_pct)}{reset(five.get('resets_at'))}")
    if seven_pct is not None:
        parts.append(f"7d {pct(seven_pct)}{reset(seven.get('resets_at'))}")
    if five_pct is None and seven_pct is None:
        parts.append(T["no_plan"])

    if ctx is not None and float(ctx) >= 85:
        advice = T["compact"]
    elif (five_pct is not None and float(five_pct) >= 80) or (seven_pct is not None and float(seven_pct) >= 80):
        advice = T["save_opus"]
    elif "opus" in str(model).lower():
        advice = T["opus_mech"]
    else:
        advice = T["ok"]
    parts.append(advice)

    print(" · ".join(parts))


if __name__ == "__main__":
    main()
