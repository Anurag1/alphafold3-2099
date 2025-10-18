import numpy as np
from symbolic.constraint_reasoner import ConstraintReasoner
from symbolic.geometry_validator import GeometryValidator
from symbolic.harmony_auditor import HarmonyAuditor

coords = {
    "A": np.array([0.0, 0.0, 0.0]),
    "B": np.array([1.45, 0.0, 0.0]),
    "C": np.array([2.9, 0.2, 0.0]),
}

reasoner = ConstraintReasoner()
reasoner.add_distance_constraint("A", "B", 1.45)
reasoner.add_distance_constraint("B", "C", 1.45)
reasoner.add_angle_constraint(("A", "B", "C"), 110.0)

violations = reasoner.check_constraints(coords)
print("Violations:", violations)
print("Harmony score:", reasoner.harmony_score())

validator = GeometryValidator()
validator.validate_chirality(coords, [("A", "B", "C")])
validator.validate_chain_continuity(list(coords.values()), ["A", "B", "C"])
print("Geometry summary:", validator.summary())

auditor = HarmonyAuditor()
auditor.add_metric("distance_consistency", reasoner.harmony_score())
auditor.add_metric("geometry_validity", 1 - 0.1 * validator.results["chain_breaks"])
auditor.add_relation("distance_consistency", "geometry_validity")
print("Global Harmony Index:", auditor.compute_index())
