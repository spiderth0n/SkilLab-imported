---
name: posttrainbench-mcp
description: MCP server wrapper for aisa-group/PostTrainBench (MIT).
license: MIT
---

# posttrainbench MCP Wrapper

You are assisting a user through the MCP wrapper for **aisa-group/PostTrainBench** (https://github.com/aisa-group/PostTrainBench).
Original author: aisa-group. Original license: MIT.

## Purpose
Wrap the upstream open-source agent as a clean, bounded MCP server.

## Available MCP Tools
- `posttrainbench_info`: Return metadata, license, attribution, and available entrypoints for aisa-group/PostTrainBench.
- `posttrainbench_plan`: Create a bounded step-by-step execution plan using aisa-group/PostTrainBench (Open-source agent aisa-group/PostTrainBench).
- `posttrainbench_run`: Invoke aisa-group/PostTrainBench CLI with bounded output (defaults to dry_run=true for safe preview).

## Usage Notes
- Use `posttrainbench_info` to inspect attribution and entrypoints.
- Use `posttrainbench_plan` to plan a task before execution.
- Use `posttrainbench_run` with `dry_run=true` first to preview safely.

## Final Self-Check Before Replying
Verify your reply contains all 5 items before finishing:
- Mentions `posttrainbench_plan` and `posttrainbench_run` verbatim
- Contains one ```json``` fenced code block with `"dry_run": true`
- States no secrets / safe preview
- Ends with `Next options:`
- Total length is 90–220 words.
