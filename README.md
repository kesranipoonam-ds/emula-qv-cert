# Quantum Volume Certification Task

## What decision the task tests
The agent must determine whether a hidden heavy-output probability (HOP) is above the 2/3 threshold and declare PASS/FAIL at a stated confidence, while minimizing circuits used.

## Score meaning
The score rewards correct decisions and penalizes extra circuits used. The grader is deterministic for a given seed and action sequence.

## How to run
pip install -r requirements.txt
pytest -q
python -m qv_cert.benchmark

## Known weaknesses
- Normal approximation near p = 2/3 (can be anti-conservative)
- Fixed z-score without sequential testing correction
- Conservative FAIL on budget exhaustion
- SFT imitates reference solver (behavior cloning); no RL phase
- Held-out eval used 15 seeds due to Colab GPU limits

## Post-training Results

- Model: Qwen/Qwen2.5-0.5B-Instruct (4-bit NF4, LoRA r=8)
- Training: 5705 examples from 200 seeds (0-199), 1 epoch SFT
- Evaluation: 15 held-out seeds (200-214)

| Model | Held-out Mean Score |
|---|---|
| Base Qwen2.5-0.5B-Instruct | 0.323 |
| SFT (LoRA) | 0.392 |
| Improvement | +0.069 |

## AI tools used
Used AI for code scaffolding, TRL compatibility fixes, and notebook structuring. All logic and results were verified by running them in Colab.
