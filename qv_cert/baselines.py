def constant_pass(agent):
    agent.declare("PASS", 0.6)


def constant_fail(agent):
    agent.declare("FAIL", 0.6)


def naive_heuristic(agent):
    for _ in range(min(100, agent.budget_left)):
        agent.run_circuit(100)
    if not agent.history:
        agent.declare("FAIL", 0.5)
        return
    total_h = sum(h for h, _ in agent.history)
    total_s = sum(s for _, s in agent.history)
    p_hat = total_h / total_s
    decision = "PASS" if p_hat > (2 / 3) else "FAIL"
    agent.declare(decision, 0.8)
