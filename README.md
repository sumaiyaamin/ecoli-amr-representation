# E. coli AMR: genomic representation and generalizability

Does the genomic representation that works best on randomly held-out E. coli isolates also work on new lineages and on independent populations?

## Research question

How do genomic feature representations (AMR genes, SNPs, k-mers, pangenome/unitigs) change the predictive performance and generalizability of machine-learning models for phenotypic antimicrobial resistance in E. coli, under random, lineage-aware and independent external validation?

## Hypotheses

- H1: performance differs by representation, and the best one depends on the antibiotic.
- H2: for some antibiotic and representation pairs, random-split performance is higher than lineage-aware performance.
- H3: external performance differs from internal performance, depending on population shift and phenotype harmonization.
- H4: the best representation under random validation is not always the best under external validation.
- H5: feature rankings change across lineages if some signals reflect population structure.

## Design in one paragraph

One harmonized cohort. Same isolates, same labels, same algorithms, same tuning budget for every feature family. Three evaluation regimes: random stratified CV, lineage-blocked CV, and a locked independent external cohort. Feature selection and tuning happen only inside training folds. No isolate or near-identical genome crosses a partition.

## Repo layout

```
config/            all settings (antibiotics, paths, seeds, thresholds)
data/raw/          downloaded files (not tracked by git)
data/interim/      QC and lineage calls (not tracked)
data/processed/    feature matrices and label tables (not tracked)
docs/              data plan, validation design, search log
metadata/          small tracked tables (accession lists, split files)
notebooks/         exploration only, no pipeline logic
results/           tables and figures
scripts/           numbered command-line steps, run in order
src/ecoli_amr/     reusable code (splits, models, evaluation)
tests/             leakage and sanity tests
```

## Run order

1. `scripts/01_collect_metadata.py` pull phenotype and genome metadata
2. `scripts/02_harmonize_phenotypes.py` one breakpoint standard, one label rule
3. `scripts/03_qc_and_lineage.py` genome QC, sequence type, phylogroup, clusters
4. `scripts/04_build_features.py` genes, SNPs, k-mers, pangenome/unitigs
5. `scripts/05_make_splits.py` random, lineage-blocked, external
6. `scripts/06_train_evaluate.py` same pipeline for every feature family
7. `scripts/07_report.py` tables, figures, feature stability

## Setup

```
conda env create -f environment.yml
conda activate ecoli-amr
pip install -e .
pytest
```

## Rules

- Do not commit raw data. Commit accession lists and split files instead.
- The external cohort stays locked until the final run.
- Report null results.
- Every number in the paper must come from a saved run in `results/`.

See `docs/DATA.md` for the dataset plan and `docs/VALIDATION.md` for the split design.
