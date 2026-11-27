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
2. `code/glucose_tables.ipynb` reads the sheets of the workbooks in `data/raw/` with
   pandas, cleans each sheet, merges in its glucose concentration and temperature from
   `data/raw/conditions.csv`, and combines the sheets into one table.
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

- `data/processed/ecoli-growth-glucose-combined.csv`: the 36 sheets as one table, 10,404
  readings, with the columns `time_minutes`, `growth_av` (the optical density, mean of
  eight wells), `time_h` (culture time rounded to the nearest 5 minutes, in hours),
  `glucose_pct` and `temperature_c`.
- `data/processed/ecoli-growth-glucose.nc`: the optical density as a labelled array
  (glucose concentration × temperature × time, 4 × 9 × 289), with its source, creators,
  licence and units, and the gaps in the source metadata, as attributes.

## Observations and interpretation

- The highest optical density lies between 0.41 and 0.82. Only three conditions reach
  more than 0.7: 0.1 % glucose at 31 and 33 °C, and 2 % glucose at 35 °C. At 45 °C, all
  four glucose concentrations stay lowest, between 0.41 and 0.42.
- More glucose does not give a higher optical density in this data: 0.1 % glucose reaches
  the highest values at 29, 31, 33 and 37 °C.
- What a colleague would need to reuse the file, and the source does not say: the strain,
  the medium apart from glucose, the instrument and plate type, the wavelength, whether
  the optical density is blank-corrected, and what `b`, `n` and `n2` in the sheet names
  mean. Recorded as attributes of `ecoli-growth-glucose.nc` with the value
  "not stated in the source".
- The temperature the plate reader logged (`T° 600`) in sheet `35_0.1%n` is 37.0–37.1 °C,
  not 35 °C. `conditions.csv` keeps 35 °C, as the sheet name gives it; the source does
  not say which one is right.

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
