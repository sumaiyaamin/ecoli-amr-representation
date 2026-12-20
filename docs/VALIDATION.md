# Validation design

Same isolates, labels, algorithms and tuning budget for every feature family.

## Regime A: random stratified CV
5 folds, stratified by label. Near-identical genomes are kept together (see leakage rule), so this is a fair random baseline and not a leaky one.

## Regime B: lineage-blocked CV
Grouped CV where whole groups are held out. Group by sequence type first. Repeat with phylogroup and with Mash clusters as a check. Groups too small to split get merged into an "other" group, decided before looking at results.

## Regime C: independent external
Train on the full main cohort, tune only inside it, test once on the locked external cohort.

## Leakage rules
- Feature selection, scaling, thresholds and tuning run only on training folds.
- No pair of genomes under the near-identical Mash distance crosses train and test.
- The external cohort is not used for any choice, including antibiotic choice or feature filters.
- Simple baselines in every regime: known AMR genes only, and a majority-class model.

## Metrics
AUROC, AUPRC, MCC, balanced accuracy, sensitivity, specificity. Per antibiotic, with confidence intervals (bootstrap over test isolates). Do not average away drug differences.

## Comparisons to report
- A vs B vs C per feature family and antibiotic (H2, H3).
- Ranking of families in A vs C (H4).
- Feature stability across folds and lineages (H5).
