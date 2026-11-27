# E. coli growth across four glucose concentrations

This experiment combines the growth curves of *E. coli* at nine temperatures and four
glucose concentrations into one table, compares the conditions, and stores the curves
together with their metadata.

Structured metadata, input and output paths and the software environment are recorded in
[`metadata.yml`](metadata.yml).

## Purpose

How do glucose concentration and temperature together change the growth of *E. coli*?
What does someone need to know to reuse these growth curves?

## Method

1. The optical density of eight wells per condition was read on a plate reader every
   5 minutes for 24 hours (see Data credit). The column `Average` is the mean of the
   eight wells, computed in the source workbook; `tcultivo (min)` is the culture time in
   minutes.
2. `code/glucose_tables.ipynb` reads all 36 sheets of the four workbooks in `data/raw/`
   with pandas, cleans them into one table and merges it with `data/raw/conditions.csv`,
   which gives each sheet's glucose concentration and temperature.
3. The same notebook stores the growth curves as a labelled array with xarray, with the
   source, units and licence as attributes, and saves it as a netCDF file.

## Files and names

- `data/raw/` holds the data as it came from its source. Nothing in it is ever changed.
  - `Repo0·1pct.xlsx`, `Repo0·5pct.xlsx`, `Repo1pct.xlsx`, `Repo2pct.xlsx`: the original
    workbooks for 0.1, 0.5, 1 and 2 % glucose, one sheet per temperature, downloaded at
    setup.
  - `conditions.csv`: one row per sheet, with the workbook, the sheet name, the glucose
    concentration in % (`glucose_pct`) and the temperature in °C (`temperature_c`), both
    as the workbook and sheet names give them.
- `data/processed/` holds tables and arrays the code computes from raw data.
- File names are lowercase, with words joined by hyphens and no spaces: the dataset, the
  conditions, then what was done, for example `ecoli-growth-glucose-combined.csv`.

## Data generated or processed

- <processed data file and its meaning>

## Observations and interpretation

- What was expected?
- What was observed?
- What errors, warnings or unexpected results occurred?

## Reproducing this experiment

1. Open the experiment folder in JupyterLab.
2. Run `code/glucose_tables.ipynb` from top to bottom (Run → Run All Cells).

## Limitations and next steps

- One plate reader run per condition.

## Data credit

The data is "Optical Density Data from the Growth of *Escherichia coli* at Different
Temperatures and Glucose Concentrations" by María Isabel González Siso, Manuel Becerra,
Daniel Torrecilla, Ana-María Díaz-Díaz, Jorge López-Beceiro and Ramón Artiaga, published on
Zenodo under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/):
<https://doi.org/10.5281/zenodo.19416053>. `conditions.csv` lists the conditions as the
names of its workbooks and sheets give them.
