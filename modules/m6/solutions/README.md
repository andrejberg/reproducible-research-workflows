# M6 reference solution

The exercises are in `modules/m6/README.md` (in your project:
`work/rrw-workshop/M6_INSTRUCTIONS.md`). This folder shows what a complete answer looks
like:

- `experiment/` — the files of
  `work/rrw-workshop/experiments/2026-11-10_ecoli-growth-glucose/` that change in a
  complete experiment: `README.md` (results and the list of what is missing),
  `metadata.yml` (outputs, provenance, author, dates, status) and
  `code/glucose_tables.ipynb` (one answer to each task cell). The workbooks and the files
  in `data/processed/` are not included: the setup downloads the workbooks, and the
  notebook writes the rest.
- `journal-entry.md` — the entry at the top of `work/rrw-workshop/journal.md`, from EX3.

Names and dates in the solution (author, `2026-12-01`) are examples. The LLM writes
different code each time; the results below do not depend on it.

## Results that do not depend on the LLM

- The four workbooks hold 36 sheets, nine temperatures (29–45 °C in steps of 2 °C) per
  glucose concentration, each with 289 readings. The combined table has 10,404 rows.
- The highest optical density per condition (rounded):

  - 0.1 % glucose: 0.64, 0.78, 0.73, 0.67, 0.67, 0.61, 0.54, 0.47, 0.41
  - 0.5 % glucose: 0.53, 0.67, 0.62, 0.65, 0.63, 0.64, 0.63, 0.56, 0.41
  - 1 % glucose: 0.53, 0.68, 0.61, 0.58, 0.58, 0.61, 0.52, 0.52, 0.42
  - 2 % glucose: 0.54, 0.66, 0.68, 0.82, 0.57, 0.65, 0.52, 0.52, 0.42

  for 29, 31, 33, 35, 37, 39, 41, 43 and 45 °C. Above 0.7: 0.1 % at 31 °C (0.778) and
  33 °C (0.734), and 2 % at 35 °C (0.816).
- The labelled array has the shape 4 × 9 × 289 and no missing values. The netCDF file is
  about 87 kB, the combined CSV file about 640 kB.

## EX1: Clean and combine tables

- Step 1: the differences between the sheets are the reason to clean before combining.
  Besides the two names of the temperature column and the well numbers, `B1bl43` (sheet
  `43_0.1%`) and `A10bl` (sheet `41_1%n`) are extra wells; the source does not say what
  they are. The sheets of `Repo0·5pct.xlsx` are not in temperature order. Keeping only
  the columns that all sheets share, `tcultivo (min)` and `Average`, avoids all of it.
- Step 2: the first reading of a sheet is at 4.2 to 4.7 minutes, so the times of two
  sheets differ by up to half a minute. `(time_min / 5).round() * 5 / 60` puts each
  reading on the nearest 5 minutes: 5, 10, …, 1445 minutes, or 0.083 to 24.083 hours. With
  the same times in every sheet, the curves line up in one array in EX2. The column
  `Time` (`HH:MM:SS`, which turns into `1 day, 0:04:27` after 24 hours) is left out:
  `tcultivo (min)` holds the same information as a number.
- Step 3: `growth.merge(conditions, on=["workbook", "sheet"])` adds `glucose_pct` and
  `temperature_c` to each reading. Merging on both columns keeps each reading with
  its own workbook, even where two workbooks have sheets of the same name. `groupby([...])["od"].max()` gives one value per condition, and
  `.unstack()` turns the temperatures into columns. `highest[highest > 0.7]` keeps the
  three conditions listed above.
- Step 4: the commit holds the notebook and the combined CSV file. The raw workbooks
  stay unchanged.

## EX2: Store data with its metadata

- Step 1: `set_index(["glucose_pct", "temperature_c", "time_h"])["od"].to_xarray()`
  turns the long table into a three-dimensional array; each reading lands at its glucose
  concentration, temperature and time. `od.attrs` holds the metadata of the values,
  `od["time_h"].attrs` that of a coordinate. The optical density has no unit, so `od`
  gets none.
- Step 2: `od.to_netcdf(...)` writes the file; xarray picks the scipy engine, the only
  netCDF engine in the lab. `xr.load_dataarray` reads the whole file into memory and
  closes it, so the file can be written again in EX3 (`xr.open_dataarray` would keep it
  open). The attributes come back unchanged, including the accented names.
- Step 3: a possible list, which `experiment/README.md` § Observations and interpretation
  also gives: the strain, the medium apart from glucose, the instrument and plate type, the
  wavelength (the column `T° 600` suggests 600 nm, but the record does not say it),
  whether the optical density is blank-corrected, and what `b`, `n` and `n2` in the sheet
  names mean. A group that compares the logged temperature with the sheet names finds that
  sheet `35_0.1%n` logged 37.0–37.1 °C. Record such a finding; do not correct the data
  with a guess.
- Step 4: the commit holds the notebook, `README.md` and `ecoli-growth-glucose.nc`.

## EX3: Record what the source does not say

- Step 2: one attribute per gap, each with "not stated in the source". The solution
  records six. A value such as "not stated in the source" is better than leaving the
  attribute out: an absent attribute could mean that nobody checked.
- Step 3: the attributes printed include the gaps. `check.sel(glucose_pct=1.0,
  temperature_c=37)` selects one curve by its labels, not by position. xarray's `.plot()`
  names the y axis "optical density, mean of eight wells" from `long_name`, the x axis
  `time_h [h]` from the coordinate's `units`, and the title
  `temperature_c = 37 [°C], glucose_pct = 1.0 [%]`. The curve rises from 0.14 to about
  0.58.
- Step 4: see `experiment/metadata.yml`.
- Step 5: see `journal-entry.md`.
- Step 6: the commit holds the notebook, `metadata.yml`, `journal.md` and the netCDF file,
  which changed because it now has more attributes.

## Skills covered

Each M6 skill, with the exercise step that practises it:

- clean tabular data with pandas — EX1 2 (keep and rename columns, put the time on one
  axis)
- filter and select data — EX1 2 (select columns), EX1 3 (keep the conditions above
  0.7), EX3 3 (select one condition by its labels)
- group and aggregate data — EX1 3 (highest optical density per glucose concentration and
  temperature)
- merge tables — EX1 3 (the readings with `conditions.csv`)
- create labelled arrays with xarray — EX2 1
- attach metadata as attributes — EX2 1 (source, creators, licence, units), EX3 2 (the
  gaps)
- save data together with metadata — EX2 2 and EX3 2 (netCDF), EX3 3 (the attributes and
  labels come back from the file)

Requirements from earlier modules used here: read files with pandas (EX1 1), write files
with pandas (EX1 2), lists and dictionaries (EX1 1–2: `sheets` and its keys), loops (EX1
2), numpy arrays (the values of `od`), plots with matplotlib (EX3 3, through xarray),
prompt an LLM for code (EX1 2–3, EX2 1–2, EX3 2–3), commit an experiment entry (EX1 4,
EX2 4, EX3 6).
