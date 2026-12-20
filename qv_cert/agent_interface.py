class AgentInterface:
    def __init__(self, env):
        self._env = env
        self.history = []
        self.decision = None
        self.confidence = None

    def run_circuit(self, shots: int):
        heavy, s = self._env._run_circuit_internal(shots)
        self.history.append((heavy, s))
        return heavy, s

    def declare(self, decision: str, confidence: float):
        if decision not in ("PASS", "FAIL"):
            raise ValueError("Decision must be PASS or FAIL")
        if not (0.5 <= confidence <= 1.0):
            raise ValueError("Confidence must be between 0.5 and 1.0")
        self.decision = decision
        self.confidence = confidence

    @property
    def budget_left(self):
        return self._env.max_circuits - self._env.circuits_used
