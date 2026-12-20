import math


def solve_reference(agent, z: float = 2.0, min_circuits: int = 20, shots_per_circuit: int = 200):
    total_heavy = 0
    total_shots = 0
    while agent.budget_left > 0:
        h, s = agent.run_circuit(shots_per_circuit)
        total_heavy += h
        total_shots += s
        p_hat = total_heavy / total_shots
        se = math.sqrt(max(p_hat * (1 - p_hat), 1e-9) / total_shots)
        if len(agent.history) >= min_circuits:
            if p_hat - z * se > (2 / 3):
                agent.declare("PASS", 0.977)
                return
            if p_hat + z * se < (2 / 3):
                agent.declare("FAIL", 0.977)
                return
    agent.declare("FAIL", 0.5)
