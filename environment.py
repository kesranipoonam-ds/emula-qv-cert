import numpy as np


class QVEnvironment:
    def __init__(self, seed: int, max_circuits: int = 200, max_shots_per_circuit: int = 1000):
        self._rng = np.random.default_rng(seed)
        self._seed = seed
        self._true_hop = float(self._rng.uniform(0.62, 0.71))
        self.max_circuits = max_circuits
        self.max_shots_per_circuit = max_shots_per_circuit
        self.circuits_used = 0
        self.total_shots_used = 0

    def _run_circuit_internal(self, shots: int):
        if self.circuits_used >= self.max_circuits:
            raise RuntimeError("Circuit budget exhausted")
        if not (1 <= shots <= self.max_shots_per_circuit):
            raise ValueError("Invalid number of shots")
        heavy_count = int(self._rng.binomial(shots, self._true_hop))
        self.circuits_used += 1
        self.total_shots_used += shots
        return heavy_count, shots
