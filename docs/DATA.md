# Data plan

Accessions and counts below were NOT verified yet. Task 1 is to check each source and fill the audit table at the bottom.

## Training and internal validation cohort

**BV-BRC (formerly PATRIC) AMR phenotypes.** Genome records with lab-derived AST results, many with MIC, plus testing standard and method. Large and easy to bulk download. Mixed sources, so labels need harmonizing.

**NCBI Pathogen Detection and NCBI AST (BioSample antibiograms).** E. coli isolates with SRA reads and AST results, including NARMS surveillance isolates. Good for a second large source.

Use one of these as the main cohort, or combine them after removing duplicate BioSamples.

## Independent external cohorts (pick at least one)

Keep these out of training, tuning and feature selection.

- UK bloodstream E. coli collection used by Moradigaravand et al. 2018 (BSAC bacteraemia isolates, MIC for about 11 antibiotics). Check ENA accessions in that paper.
- Nsubuga et al. 2024 multi-country Africa E. coli data. Check the data availability statement of the paper.
- Moat et al. 2025 data. Check the data availability statement.
- Gerada et al. 2026 data, if it has a clearly separate external set.

A geographic or source difference from the training cohort is what makes it external. Pick the external set after you see which cohort is the main one.

## Rules before any modelling

1. Match by BioSample and SRA/assembly accession. Remove every external isolate from the training cohort. BV-BRC may already contain some of the published cohorts.
2. Remove near-identical genomes across cohorts with Mash (see `leakage` in config).
3. Keep only isolates with a genome AND a measured phenotype for that antibiotic.
4. Use one breakpoint standard and version for all cohorts. Re-interpret MIC values yourself when MIC is available. Record this per cohort.
5. Keep per-antibiotic counts of resistant and susceptible isolates. Drop antibiotics with too few resistant isolates in either cohort (meropenem is likely too rare).

## Audit table (fill this first)

| Source | Accession or query | E. coli isolates | With genome | Antibiotics | MIC or S/I/R | Breakpoint standard | Country and years | Role |
|---|---|---|---|---|---|---|---|---|
| BV-BRC | | | | | | | | train |
| NCBI AST | | | | | | | | train or extra |
| UK BSAC | | | | | | | | external |
| Africa (Nsubuga) | | | | | | | | external |

## Tools per feature family

| Family | Tool | Output |
|---|---|---|
| genes | AMRFinderPlus on assemblies | gene presence/absence matrix |
| snps | snippy against one reference (for example MG1655), or AMRFinderPlus point mutations | SNP matrix |
| kmers | KMC (k=31), keep k-mers in 5 to 95 percent of isolates | sparse presence/absence |
| pangenome | Panaroo gene presence/absence (unitigs with ggCaller or unitig-caller as a later step) | matrix |
| lineage | mlst (sequence type), Mash distances, phylogroup typing | group labels for splits |

Use the same isolates in every family. Isolates that fail any family are dropped from all families.
