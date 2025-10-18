import sympy as sp
import numpy as np

class ConstraintReasoner:
    def __init__(self):
        self.constraints = []
        self.violations = []

    def add_distance_constraint(self, atom_a, atom_b, expected, tol=0.05):
        self.constraints.append(("distance", atom_a, atom_b, expected, tol))

    def add_angle_constraint(self, atoms, expected_deg, tol=5.0):
        self.constraints.append(("angle", atoms, expected_deg, tol))

    def check_constraints(self, coords):
        self.violations.clear()
        for c in self.constraints:
            if c[0] == "distance":
                _, a, b, exp, tol = c
                dist = np.linalg.norm(coords[a] - coords[b])
                if abs(dist - exp) > tol:
                    self.violations.append(f"Distance({a},{b})={dist:.2f}, expected {exp}±{tol}")
            elif c[0] == "angle":
                _, (a, b, c_), exp, tol = c
                ab = coords[a] - coords[b]
                cb = coords[c_] - coords[b]
                cosang = np.dot(ab, cb) / (np.linalg.norm(ab) * np.linalg.norm(cb))
                angle = np.degrees(np.arccos(np.clip(cosang, -1.0, 1.0)))
                if abs(angle - exp) > tol:
                    self.violations.append(f"Angle({a}-{b}-{c_})={angle:.1f}, expected {exp}±{tol}")
        return self.violations

    def harmony_score(self):
        if not self.constraints:
            return 1.0
        return 1.0 - len(self.violations) / len(self.constraints)
