# Data schema

Every measured or imported value must retain provenance. Do not merge “present in plant” with “delivered in a cup.”

Core tables:

- `candidates`: taxon, plant part, food context, accessibility, preparation and safety gate.
- `compounds`: normalized identity, PubChem identifiers/structure, class, source plant, stability status.
- `nutrients`: FoodData Central ID, nutrient ID, amount, basis, serving, uncertainty and source.
- `infusion_observations`: mass, water volume, temperature, time, pH, vessel, filtration, analytical method, concentration before/after, recovery %, replicate count.
- `preparation_temperatures`: evidence-backed temperature/time ranges and confidence; these are starting conditions, not efficacy claims.
- `interactions`: entity pair, interaction type, evidence level, direction, mechanism, confidence and citation.
- `sources`: DOI/URL, access date, source type, license, extracted claim, reviewer and notes.

Required qualifiers for claims: `evidence_level` (`measured`, `clinical`, `animal`, `in_vitro`, `mechanistic`, `hypothesis`), `source_ids`, `uncertainty`, and `scope`.
