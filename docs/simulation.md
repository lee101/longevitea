# Simulation v0.1

This first simulation is a sensitivity and prioritization tool, not a biological model. The prior values in `data/simulation_priors.csv` are explicitly provisional placeholders informed by the literature review and accessibility judgments. They must be replaced with measured cup-level concentrations and uncertainty intervals.

The model samples one-to-three ingredient blends, computes a coverage/diversity/accessibility objective, and subtracts penalties for uncertainty, caffeine, possible iron-interaction risk, and safety flags. Diversity is now defined by explicit chemical/plant groups, so green, white, and black tea share one `camellia` group. Ginkgo is excluded by a hard safety gate in this run. The command emits both a baseline ranking and a mixed-group ranking with at least two ingredients and two groups, with duplicate compositions collapsed.

The output is intended to answer: “Which blends should we measure next?” It cannot answer: “Which blend increases lifespan?” A later version should replace the scalar score with a Pareto frontier over extraction yield, evidence quality, sensory acceptance, cost, caffeine, and safety uncertainty.
