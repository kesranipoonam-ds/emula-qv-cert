import numpy as np
from qv_cert.environment import QVEnvironment
from qv_cert.agent_interface import AgentInterface
from qv_cert.reference_solver import solve_reference
from qv_cert.baselines import constant_pass, constant_fail, naive_heuristic
from qv_cert.grader import grade_episode


def evaluate_solver(solver_fn, seeds=range(50)):
    scores = []
    circuits_list = []
    for seed in seeds:
        env = QVEnvironment(seed=seed)
        agent = AgentInterface(env)
        solver_fn(agent)
        score = grade_episode(agent, env)
        scores.append(score)
        circuits_list.append(env.circuits_used)
    return {
        "mean_score": float(np.mean(scores)),
        "accuracy": float(np.mean([1 if s > 0.5 else 0 for s in scores])),
        "avg_circuits": float(np.mean(circuits_list))
    }


if __name__ == "__main__":
    solvers = {
        "Reference": solve_reference,
        "Const PASS": constant_pass,
        "Const FAIL": constant_fail,
        "Naive": naive_heuristic
    }
    print(f"{'Solver':<15} | {'Mean Score':<12} | {'Avg Circuits':<12}")
    print("-" * 45)
    for name, fn in solvers.items():
        res = evaluate_solver(fn)
        print(f"{name:<15} | {res['mean_score']:<12.3f} | {res['avg_circuits']:<12.1f}")
