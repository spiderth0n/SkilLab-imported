# QG Scorecard — posttrainbench

- **Source repo**: aisa-group/PostTrainBench
- **Status**: `passed` (threshold 80.0, target 100.0)
- **Model / Seeds**: `qwen2.5:1.5b` / seeds [42, 43, 44] (temperature 0.0, min across seeds)
- **Applied tuning blocks**: strict-checklist

| Stage | Alone Min | Alone Samples | Chain Min | Chain Samples | Fails |
|---|---:|---|---:|---|---|
| Before | 91.67 | [91.67, 91.67, 91.67] | 91.67 | [91.67, 91.67, 91.67] | has-next-options |
| After | 91.67 | [91.67, 91.67, 91.67] | 91.67 | [91.67, 91.67, 91.67] | has-next-options |
