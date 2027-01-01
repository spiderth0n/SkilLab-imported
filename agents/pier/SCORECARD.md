# QG Scorecard — pier

- **Source repo**: datacurve-ai/pier
- **Status**: `passed` (threshold 80.0, target 100.0)
- **Model / Seeds**: `qwen2.5:1.5b` / seeds [42, 43, 44] (temperature 0.0, min across seeds)
- **Applied tuning blocks**: full-example-reply

| Stage | Alone Min | Alone Samples | Chain Min | Chain Samples | Fails |
|---|---:|---|---:|---|---|
| Before | 91.67 | [91.67, 91.67, 91.67] | 91.67 | [91.67, 91.67, 91.67] | has-next-options |
| After | 100.0 | [100.0, 100.0, 100.0] | 100.0 | [100.0, 100.0, 100.0] | none |
