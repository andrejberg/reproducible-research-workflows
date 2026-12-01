# Proteins in brain microvessels of 5xFAD mice

This experiment summarises the runs of a published proteomics dataset one at a time: how
many proteins each run quantified, and which are the most abundant. It does this with a
script that runs in the terminal, so the same summary can be repeated for any run and any
protein table of the same format.

Structured metadata, input and output paths and the software environment are recorded in
[`metadata.yml`](metadata.yml).

## Purpose

How many proteins does each run quantify, and which proteins dominate it? The answer is a
first quality check of a run before any comparison between groups.

## Method

1. Microvessels were isolated from the brains of 5xFAD mice, a model of amyloid-β
   pathology, and of wild-type mice. Their membrane proteins were measured by mass
   spectrometry, one run per mouse, and quantified with DIA-NN (see Data credit).
2. `code/top_proteins.ipynb` reads DIA-NN's protein table, summarises one run and writes
   its most abundant proteins to `results/tables/`.
3. `code/protein_summary.py` does the same as a script with command-line options. Its
   default values are in `workflow.toml`.

## Files and names

- `data/raw/` holds the data as it came from its source. Nothing in it is ever changed.
  - `5xfad.pg_matrix.tsv`: DIA-NN's protein table, one row per protein group. Six
    columns describe the protein (`Protein.Group`, `Protein.Names`, `Genes`,
    `First.Protein.Description`, `N.Sequences`, `N.Proteotypic.Sequences`), then one
    column of intensities per run, named after the run's raw file. An empty value means
    that the run did not quantify the protein.
  - The eight runs are `190925_Elena_0022` to `190925_Elena_0031`. By the source's
    analysis script, the first four are 5xFAD mice and the last four wild-type mice.
- `workflow.toml` holds the settings of `code/protein_summary.py`.
- `results/tables/` holds tables the code computes, named after the run, for example
  `190925_Elena_0022-top-proteins.csv`.
- File names are lowercase, with words joined by hyphens and no spaces. The raw table and
  the run names keep their names from the source.

## Data generated or processed

- `results/tables/<run>-top-proteins.csv`: the most abundant proteins of one run, with
  their intensity and log2 intensity, one file per run.

## Observations and interpretation

- The 5xFAD runs quantify 1904 to 2630 proteins each, the JNPL3 runs 2489 to 3152.
- Four of the ten most abundant protein groups of run `190925_Elena_0027` are
  contaminants (`Cont_`), such as trypsin from the digestion and bovine albumin. Without
  them, the run quantifies 2606 proteins, and myelin proteolipid protein (Plp1) leads.
- A wrong run name stops the script with the list of runs in the table, instead of a
  `KeyError`.

## Reproducing this experiment

1. Open a terminal in the experiment folder.
2. Summarise a run of the 5xFAD table, without contaminants:

   ```bash
   python code/protein_summary.py 190925_Elena_0027 --top 3 --exclude-contaminants
   ```

3. Fetch the JNPL3 table from the same record into the project's `shared/data/`, and
   summarise one of its runs:

   ```bash
   cd ../..
   python shared/code/fetch_record.py 18300074 --file jnpl3.pg_matrix.tsv
   cd experiments/2026-11-12_microvessel-proteins
   python code/protein_summary.py 240816_Mikko_0003 --input ../../shared/data/zenodo-18300074/raw/jnpl3.pg_matrix.tsv --exclude-contaminants
   ```

`python code/protein_summary.py --help` lists all options. Their default values are in
`workflow.toml`.

## Limitations and next steps

- Intensities are as DIA-NN wrote them, without normalisation between runs, so the
  summary compares the runs' coverage, not protein amounts between groups.

## Data credit

The protein table is `5xfad.pg_matrix.tsv` from "R workflow for 'Distinct differences in
the membrane proteomic changes in the brain microvasculature of mouse models of tauopathy
and amyloid-β pathology'" by Jooseppi Hyvärinen, published on Zenodo under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/):
<https://doi.org/10.5281/zenodo.18300074>.
