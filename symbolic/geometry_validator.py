import numpy as np

class GeometryValidator:
    def __init__(self):
        self.results = {}

    def validate_chirality(self, coords, triads):
        fails = 0
        for t in triads:
            a, b, c = coords[t[0]], coords[t[1]], coords[t[2]]
            mat = np.linalg.det(np.stack([a, b, c]))
            if mat < 0:
                fails += 1
        self.results["chirality_violations"] = fails
        return fails

    def validate_chain_continuity(self, coords, sequence):
        max_gap = 2.0
        gaps = [i for i in range(len(sequence) - 1)
                if np.linalg.norm(coords[i + 1] - coords[i]) > max_gap]
        self.results["chain_breaks"] = len(gaps)
        return gaps

    def summary(self):
        return self.results
