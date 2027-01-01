# SkilLab-imported

Quality-gated MCP server wrappers for open-source agents discovered, wrapped, fine-tuned, and verified by [SkilLab-MCP](https://github.com/spiderth0n/SkilLab-MCP).

## Structure

Each imported agent lives in its own folder under `agents/<slug>/` and contains:

- `ORIGINAL.md` — Full credit to the original creator: repository URL, author, original license, and the exact commit SHA imported from.
- `LICENSE` — The original repository's license file, preserved verbatim.
- `server.py` — Standalone cross-platform MCP server wrapper (stdio JSON-RPC 2.0 + HTTP `/mcp`), licensed under MIT.
- `WRAPPER_SPEC.md` — Tuned tool specification and bounded example replies.
- `eval_rubric.yaml` — Quality Gate (QG) rubric used to score the wrapper.
- `SCORECARD.json` & `SCORECARD.md` — Before and after QG scores (Ollama `qwen2.5:1.5b`, temperature 0, seeds 42/43/44, min across seeds, alone and chained) plus deploy smoke-test results.
- `manifest.json` — Machine-readable metadata and tool inventory.

See [CREDITS.md](CREDITS.md) for the complete index of credited creators.

## Licensing

- **Original agent code & references**: remain under each project's original permissive license (included in `agents/<slug>/LICENSE` and documented in `agents/<slug>/ORIGINAL.md`).
- **SkilLab MCP wrapper code & repo scaffolding**: licensed under the [MIT License](LICENSE).

## Running an imported MCP server

```bash
# Stdio MCP mode (for Claude Desktop, IDE agents, SkilLab-Router, etc.)
python3 agents/<slug>/server.py

# HTTP MCP mode
python3 agents/<slug>/server.py --http --port 8791
```

## Validation

```bash
python3 -m pytest -q
```
