# Hot-water protocol v0.1

Use this as a comparability protocol, not as a claim about ideal preparation.

1. Record botanical identity, cultivar when known, plant part, drying state, lot, mass, grind/cut size, and storage.
2. Use 250 mL measured water; record starting pH and hardness. Compare 80°C, 95°C, and 100°C conditions.
3. Use 2.0 g dry material, covered vessel, 5 and 15 minute time points. Run water-only and material-only blanks.
4. Filter consistently, record final volume and pH, and preserve aliquots for LC-MS/HPLC and mineral analysis.
5. Report concentration per cup and percent recovery relative to a validated reference extract. Never model degradation from temperature alone when oxidation, pH, light, or filtration changed.
6. Run at least three independent lots before ranking a candidate.

The first model should be a hierarchical mixed-effects model with lot and study as random effects. “Differential learning” is too ambiguous for this stage; use differential evolution or Bayesian optimization later to search blends against measured objectives, with safety constraints and uncertainty penalties.
