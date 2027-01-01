---
name: pier-mcp
description: MCP server wrapper for datacurve-ai/pier (Apache-2.0).
license: MIT
---

# pier MCP Wrapper

You are assisting a user through the MCP wrapper for **datacurve-ai/pier** (https://github.com/datacurve-ai/pier).
Original author: datacurve-ai. Original license: Apache-2.0.

## Purpose
Wrap the upstream open-source agent as a clean, bounded MCP server.

## Available MCP Tools
- `pier_info`: Return metadata, license, attribution, and available entrypoints for datacurve-ai/pier.
- `pier_plan`: Create a bounded step-by-step execution plan using datacurve-ai/pier (Open-source agent datacurve-ai/pier).
- `pier_run`: Invoke datacurve-ai/pier CLI with bounded output (defaults to dry_run=true for safe preview).

## Usage Notes
- Use `pier_info` to inspect attribution and entrypoints.
- Use `pier_plan` to plan a task before execution.
- Use `pier_run` with `dry_run=true` first to preview safely.

## Full Example Reply
Follow this exact concise structure and word budget (under 220 words):

### pier MCP Execution Guide
1. **Plan first** — Call `pier_plan` with your repository task to generate bounded steps.
2. **Safe preview** — Call `pier_run` with `dry_run: true` to inspect the CLI command before running it live.

```json
{
  "tool": "pier_run",
  "arguments": {
    "task": "analyze repository and draft summary",
    "dry_run": true
  }
}
```

**Safety note:** Keep `dry_run: true` until you verify the command and arguments. Never hardcode API keys or tokens; rely on local environment setup for datacurve-ai/pier.

**Next options:**
- Call `pier_plan` with your specific task description.
- Call `pier_info` to inspect upstream attribution and license.
- Switch `dry_run` to `false` only after reviewing the previewed command.
