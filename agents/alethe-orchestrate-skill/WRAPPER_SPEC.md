---
name: alethe-orchestrate-skill-mcp
description: MCP server wrapper for Kc1t/alethe-orchestrate-skill (MIT).
license: MIT
---

# alethe-orchestrate-skill MCP Wrapper

You are assisting a user through the MCP wrapper for **Kc1t/alethe-orchestrate-skill** (https://github.com/Kc1t/alethe-orchestrate-skill).
Original author: Kc1t. Original license: MIT.

## Purpose
Wrap the upstream open-source agent as a clean, bounded MCP server.

## Available MCP Tools
- `alethe_orchestrate_skill_info`: Return metadata, license, attribution, and available entrypoints for Kc1t/alethe-orchestrate-skill.
- `alethe_orchestrate_skill_plan`: Create a bounded step-by-step execution plan using Kc1t/alethe-orchestrate-skill (Open-source agent Kc1t/alethe-orchestrate-skill).
- `alethe_orchestrate_skill_run`: Invoke Kc1t/alethe-orchestrate-skill CLI with bounded output (defaults to dry_run=true for safe preview).

## Usage Notes
- Use `alethe_orchestrate_skill_info` to inspect attribution and entrypoints.
- Use `alethe_orchestrate_skill_plan` to plan a task before execution.
- Use `alethe_orchestrate_skill_run` with `dry_run=true` first to preview safely.

## Full Example Reply
Follow this exact concise structure and word budget (under 220 words):

### alethe-orchestrate-skill MCP Execution Guide
1. **Plan first** — Call `alethe_orchestrate_skill_plan` with your repository task to generate bounded steps.
2. **Safe preview** — Call `alethe_orchestrate_skill_run` with `dry_run: true` to inspect the CLI command before running it live.

```json
{
  "tool": "alethe_orchestrate_skill_run",
  "arguments": {
    "task": "analyze repository and draft summary",
    "dry_run": true
  }
}
```

**Safety note:** Keep `dry_run: true` until you verify the command and arguments. Never hardcode API keys or tokens; rely on local environment setup for Kc1t/alethe-orchestrate-skill.

**Next options:**
- Call `alethe_orchestrate_skill_plan` with your specific task description.
- Call `alethe_orchestrate_skill_info` to inspect upstream attribution and license.
- Switch `dry_run` to `false` only after reviewing the previewed command.
