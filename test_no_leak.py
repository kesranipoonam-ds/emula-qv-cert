from qv_cert.environment import QVEnvironment
from qv_cert.agent_interface import AgentInterface
from qv_cert.reference_solver import solve_reference


def run_full_episode(seed):
    env = QVEnvironment(seed=seed)
    agent = AgentInterface(env)
    solve_reference(agent)
    return (agent.decision, agent.confidence, env.circuits_used, env._true_hop)


def test_determinism():
    assert run_full_episode(42) == run_full_episode(42)


def test_no_leak_attributes():
    env = QVEnvironment(seed=1)
    agent = AgentInterface(env)
    assert not hasattr(agent, "true_hop")
    assert not hasattr(agent, "_true_hop")


def test_observations_are_integers():
    env = QVEnvironment(seed=1)
    agent = AgentInterface(env)
    h, s = agent.run_circuit(100)
    assert isinstance(h, int) and isinstance(s, int)
