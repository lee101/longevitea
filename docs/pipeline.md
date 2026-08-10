# Longevitea research pipeline

The project should optimize for trustworthy measurement and useful uncertainty, not for finding a single “best” tea. Every stage produces versioned artifacts and passes through explicit gates.

## 1. Discovery and candidate registry

Collect candidates from food composition databases, ethnobotanical references, tea catalogs, and literature searches. Normalize scientific names with an accepted taxon source, record plant part, geographic/cultivar context, season, processing, accessibility, and whether the material is ordinarily eaten or only sold as a supplement.

Output: `candidates.csv`, candidate aliases, and a source record for every inclusion.

Gate: reject ambiguous species, untraceable commercial powders, toxic lookalikes, and ingredients whose intended plant part is not clear.

## 2. Identity, safety, and interaction screen

Before scoring benefits, check known toxic constituents, contamination risk, pregnancy/lactation concerns, medication interactions, stimulant load, allergy families, and plausible dose limits. Keep hazard status separate from “interesting chemistry.”

Output: `hazards.csv`, `interactions.csv`, and an exclusion/hold reason.

Gate: a `do_not_prioritize` flag blocks blend simulation until a qualified review resolves it. Ginkgo is the current example.

## 3. Literature acquisition and claim extraction

Search PubMed, Crossref, USDA FoodData Central, PubChem, and open full-text repositories. Store DOI/PMID, design, population, preparation, dose, duration, comparator, outcome, effect estimate, confidence interval, risk of bias, and whether the intervention matches a cup of tea.

Output: `sources.csv` plus one structured claim row per paper, not one vague “evidence score.”

Evidence tiers: measured cup chemistry; human intervention; human observational; animal/in-vitro; tradition/marketing.

Gate: no mortality or “longevity” label is assigned to a compound based only on a mechanistic or extract study.

## 4. Standardized preparation matrix

For each candidate, run a factorial design over mass, water volume, actual liquid temperature, steep time, pH/hardness, particle size, cover, and filtration. Include water blanks, material blanks, and at least three independent lots. Tough leaves/rhizomes get an infusion versus short-decoction branch.

Output: `infusion_observations.csv`, raw instrument files, lab notebook metadata, and a sample barcode.

Gate: results are not merged across studies unless units, dry-mass basis, preparation, and analytical method are compatible.

## 5. Analytical chemistry and nutrient delivery

Use targeted LC-MS/HPLC for named compounds, broad untargeted profiling for discovery, and ICP-MS/validated mineral analysis where nutrients matter. Report concentration per cup, extraction recovery, limit of detection, replicate variance, and degradation products. For volatile compounds, use a covered vessel and a separate headspace method.

Output: normalized compound table keyed by sample and method, with PubChem CIDs/InChIKeys where possible.

## 6. Stability and transformation model

Fit compound-specific models such as extraction plus first-order loss, but only when the data support them. Use hierarchical models with lot, cultivar, study, and instrument as random effects. Flag epimerization, oxidation, hydrolysis, and precipitation instead of treating every lower parent-compound value as destruction.

Output: posterior concentration distributions at defined preparation settings—not a single point estimate.

## 7. Interaction graph

Build three separate graphs:

- chemical–chemical: co-extraction, binding, transformation, pH effects;
- compound–nutrient: absorption or chelation evidence;
- botanical–drug/safety: human, case-report, pharmacology, or mechanistic interaction.

Each edge needs direction, evidence tier, preparation match, dose, population/system, confidence, and source IDs. Unknown is a valid value; it is not neutral evidence.

## 8. Blend optimization

Optimize a Pareto frontier, not one “longevity score.” Objectives should include measured compound coverage, chemical-class diversity, sensory acceptance, accessibility/cost, caffeine, interaction burden, contaminant risk, and uncertainty. Constraints should include safety gates, maximum caffeine, maximum number of ingredients, and preparation complexity.

Use differential evolution or Bayesian optimization only after enough measured data exist. Until then, use Monte Carlo priors to choose the next experiments, not to make consumer recommendations.

Output: ranked experimental recipes, uncertainty intervals, and a reason each recipe was selected.

## 9. Validation and publication

Pre-register the primary endpoints for each experiment, keep a holdout lot, and publish failed or null results. Generate Plotly charts from processed tables through a deterministic script. Every blog statement should link to a source/claim ID, show evidence tier, and state whether the preparation matches a normal cup.

## 10. Suggested first campaign

Run six candidates across shared conditions: green tea, white tea, black tea, hibiscus, lemon balm, and ginger. Add mate as a caffeine-positive comparator. Use 2 g material/250 mL, 75/85/95 °C, 3/5/10 min, covered vessel, three lots, and targeted assays for catechins, theaflavins, anthocyanins, rosmarinic acid, gingerols/shogaols, caffeine, and basic minerals. This produces a manageable matrix before adding rare or high-uncertainty botanicals.

## Definition of done for a blend claim

A blend is not ready for public “support” language until it has: reproducible cup chemistry from independent lots; safety and interaction review; clear preparation instructions; effect sizes or delivery metrics matched to the preparation; uncertainty intervals; and prose that distinguishes association, biomarker evidence, and causal clinical evidence.
