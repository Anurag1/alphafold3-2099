from symbolic.constraint_reasoner import ConstraintReasoner

def test_distance_check():
    import numpy as np
    coords = {"A": np.zeros(3), "B": np.array([1.5, 0, 0])}
    r = ConstraintReasoner()
    r.add_distance_constraint("A", "B", 1.45)
    v = r.check_constraints(coords)
    assert isinstance(v, list)
    assert r.harmony_score() <= 1.0
