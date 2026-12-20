def grade_episode(agent, env, threshold: float = 2 / 3, penalty: float = 0.001) -> float:
    if agent.decision is None:
        return 0.0
    true_pass = env._true_hop > threshold
    agent_pass = (agent.decision == "PASS")
    correct = (true_pass == agent_pass)
    base_score = 1.0 if correct else 0.0
    efficiency_penalty = penalty * env.circuits_used
    return max(0.0, base_score - efficiency_penalty)
