# Data conventions

Raw data are immutable and should retain original filenames, instrument metadata, and acquisition dates. Processed data may be regenerated and must include a manifest containing code version, source IDs, transformation steps, and units.

Never overwrite a measured value with a literature estimate. Use a new observation row with `value_type` (`measured`, `reported`, `estimated`, `imputed`) and `evidence_tier`.

All quantities must specify basis (`dry_mass`, `fresh_mass`, `cup`, `extract`, or `body_weight`), units, serving volume, and uncertainty. Extract/supplement doses cannot be silently converted to cup doses.
