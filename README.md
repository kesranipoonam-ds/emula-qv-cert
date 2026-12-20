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
- Normal approximation near p = 2/3
- Fixed z-score without sequential correction
- Conservative FAIL on budget exhaustion

## Post-training / Transfer
(Will be updated after SFT results)
