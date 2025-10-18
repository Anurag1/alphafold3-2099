# 🧠 Symbolic Constraint Layer for Protein Folding Frameworks

Adds a deterministic symbolic verification layer to AI-based
protein modeling pipelines (OpenFold, ColabFold, etc.).

### Components
- ConstraintReasoner: algebraic verification of bond lengths & angles.
- GeometryValidator: checks topological and stereochemical invariants.
- HarmonyAuditor: computes a global consistency index.

### Example
```bash
python -m examples.symbolic_fold_demo
```

Output:
```
Violations: []
Harmony score: 1.0
Geometry summary: {'chirality_violations': 0, 'chain_breaks': 0}
Global Harmony Index: 1.0
```

### Integration
Add a call after structure generation:
```python
from symbolic.constraint_reasoner import ConstraintReasoner
reasoner = ConstraintReasoner()
violations = reasoner.check_constraints(predicted_coords)
```

### License
MIT License (2025)
