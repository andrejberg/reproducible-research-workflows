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

- EX1 and EX2 work on the 1 % workbook: 9 sheets, one per temperature (29–45 °C in steps
  of 2 °C), each with 289 readings. The combined table has 2,601 rows and the labelled
  array the shape 9 × 1157 (temperature × time in seconds); a quarter of its places hold a
  reading, the rest `nan`.
- EX3 adds the other three workbooks: 36 sheets, a combined table of 10,404 rows and an
  array of 4 × 9 × 1157 (glucose concentration × temperature × time), again a quarter of
  it filled. The netCDF file is about 340 kB, the combined CSV file about 390 kB.
- The highest optical density per condition (rounded), for 29, 31, 33, 35, 37, 39, 41,
  43 and 45 °C. EX1 shows the 1 % row; after EX3 the table has all four:

  - 0.1 % glucose: 0.64, 0.78, 0.73, 0.67, 0.67, 0.61, 0.54, 0.47, 0.41
  - 0.5 % glucose: 0.53, 0.67, 0.62, 0.65, 0.63, 0.64, 0.63, 0.56, 0.41
  - 1 % glucose: 0.53, 0.68, 0.61, 0.58, 0.58, 0.61, 0.52, 0.52, 0.42
  - 2 % glucose: 0.54, 0.66, 0.68, 0.82, 0.57, 0.65, 0.52, 0.52, 0.42

## Before EX1: a first look at a pandas table

The cells above EX1 read the sheets into the dictionary `sheets`. The loop leaves the last
sheet it read in `table`: the 45 °C sheet. A pandas table (a DataFrame) has named columns
and numbered rows; JupyterLab shows its first and last rows. `table.columns` lists the
column names, `table["Average"]` selects one column (a Series), and
`table["Average"].max()` gives its highest value, 0.42 at 45 °C. `conditions` has a row
for each of the 36 sheets of all four workbooks.

## Where `conditions.csv` comes from

`conditions.csv` is not raw data: the source gives the glucose concentration and
temperature of a curve only in the name of its sheet. `code/make_conditions.ipynb` reads
the sheet names of the four workbooks (without loading the readings), takes the
temperature and the glucose concentration from each name, for example `29_1%b` → 29 °C and
1 %, and writes the table to `data/processed/`. That is why the file sits next to the other
processed data, and why `metadata.yml` lists it under `outputs` and the notebook under
`provenance`. No exercise uses the notebook; run it to make `conditions.csv` again from the
workbooks. It stops with an error at a sheet name that does not fit the pattern, rather
than guessing.

## EX1: Clean and combine tables

- Step 1: the differences between the sheets are the reason to clean before combining.
  Besides the two names of the temperature column and the well numbers, `A10bl` (sheet
  `41_1%n`) is an extra well; the source does not say what it is. Keeping only the
  columns that all sheets share, `tcultivo (min)` and `Average`, avoids all of it.
- Step 2: `(time_minutes * 60).round().astype(int)` gives the culture time in whole
  seconds. Every reading in the source falls on a whole second, so nothing is lost, and an
  integer is an exact label: two readings at the same time get the same value, which a
  time in hours with decimals (4.716666 minutes is 0.0786111… hours) does not promise once
  it is rounded or written to a file. The first reading of a sheet is at 250, 267, 275 or
  283 seconds, so the sheets do not share their times; EX2 step 1 shows what that does to
  the array. The column `Time` (`HH:MM:SS`, which turns into `1 day, 0:04:27` after
  24 hours) is left out: `tcultivo (min)` holds the same information as a number, except
  for the last reading of 23 of the 36 sheets, where `tcultivo (min)` is 17 or 33 seconds
  earlier than `Time`. The source does not say which one is right; the solution keeps
  `tcultivo (min)` as it is. For each sheet,
  `clean.merge(conditions, on=["workbook", "sheet"])` adds `glucose_pct` and
  `temperature_c`; merging on both columns keeps each reading with its own workbook, even
  where two workbooks have sheets of the same name. Dropping `workbook` and `sheet`
  afterwards leaves five columns: `time_minutes`, `growth_av`, `time_s`, `glucose_pct`
  and `temperature_c`. The CSV file in `data/processed/` shows the same columns.
- Step 3: `growth.groupby(["glucose_pct", "temperature_c"])["growth_av"].max()` gives one
  value per condition, and `.unstack()` turns the temperatures into columns: one row
  (1 % glucose) and nine columns. The highest optical density at 1 % is 0.68 at 31 °C,
  the lowest 0.42 at 45 °C.
- Step 4: the commit holds the notebook and the combined CSV file. The raw workbooks
  stay unchanged.

## EX2: Store data with its metadata

- Step 1: `set_index(["temperature_c", "time_s"])["growth_av"].to_xarray()` turns the
  long table into a two-dimensional array; each reading lands at its temperature and time.
  With one workbook the glucose concentration is the same everywhere, so it is not a
  dimension. The array's time axis holds every time that occurs in any sheet: 1157 values,
  because the sheets started at four different seconds. Each sheet fills only the 289
  places of its own times, so three quarters of the array are `nan`. A line plot breaks at
  every `nan`, and a curve with a `nan` between all its readings looks empty; that is why
  `.sel(temperature_c=31).dropna("time_s")` first picks the curve by its label and then
  drops the times without a reading, leaving its 289 readings. The first plot labels its
  axes `growth_av` and `time_s`, the names in the data; after `long_name` and the unit are
  set, the y axis reads "optical density, mean of eight wells" and the x axis
  `time_s [s]`. `growth_av.attrs` holds the metadata of the values,
  `growth_av["time_s"].attrs` that of a coordinate.
- Step 2: the attributes complete what step 1 began. The optical density has no unit, so
  `growth_av` gets none. The file from EX2 does not say that its curves are at 1 %
  glucose; EX3 adds the concentration back as a dimension. `growth_av.to_netcdf(...)` writes the file; xarray picks the
  scipy engine, the only netCDF engine in the lab. `xr.load_dataarray` reads the whole
  file into memory and closes it, so the file can be written again in EX3
  (`xr.open_dataarray` would keep it open). The attributes come back unchanged, including
  the accented names.
- Step 3: a possible list, which `experiment/README.md` § Observations and interpretation
  also gives: the strain, the medium apart from glucose, the instrument and plate type, the
  wavelength (the column `T° 600` suggests 600 nm, but the record does not say it),
  whether the optical density is blank-corrected, and what `b`, `n` and `n2` in the sheet
  names mean. A group that compares the logged temperature with the sheet names finds that
  sheet `35_0.1%n` logged 37.0–37.1 °C (after EX3, when the 0.1 % workbook is read).
  Record such a finding; do not correct the data with a guess.
- Step 4: the commit holds the notebook, `README.md` and `ecoli-growth-glucose.nc`.

## EX3: Combine all workbooks and record the gaps

- Step 1: `WORKBOOKS` and the dimensions of the array change. With four workbooks, each
  temperature and time has up to four readings, one per glucose concentration; without
  `glucose_pct` in `set_index`, `to_xarray` stops with `cannot convert a DataFrame with a
  non-unique MultiIndex into xarray`. Because the EX1 code works on whatever is in `sheets`, rerunning
  it combines all 36 sheets: `(10404, 5)`, the table of 4 rows and 9 columns above and
  `glucose_pct: 4`. At 31 °C the four sheets started at the same second (283 s), so after
  `dropna("time_s")` each of the four curves keeps all its 289 readings. The same holds at
  29, 33 and 45 °C, and at 39 °C for all but the last reading. At 35, 37, 41 and 43 °C the
  sheets started at different seconds: `dropna("time_s")` would drop every time there, and
  each curve needs its own `dropna` before it is plotted. The 0.1 % workbook brings one more extra well,
  `B1bl43` (sheet `43_0.1%`), and the sheets of `Repo0·5pct.xlsx` are not in temperature
  order; the cleaning and the merge handle both. Only three conditions reach more than
  0.7: 0.1 % at 31 °C (0.778) and 33 °C (0.734), and 2 % at 35 °C (0.816).
- Step 2: one attribute per gap, each with "not stated in the source". The solution
  records six. `glucose_pct` gets its unit, "%", now that it is a dimension. A value such as "not stated in the source" is better than leaving the
  attribute out: an absent attribute could mean that nobody checked.
- Step 3: the attributes printed include the gaps. `check.sel(temperature_c=31)` selects
  one temperature by its label, `.dropna("time_s")` drops the times without readings, and
  `.plot.line(x="time_s")` draws one line per glucose concentration. xarray names the
  y axis "optical density, mean of eight wells" from `long_name`, the x axis `time_s [s]`
  and the legend `glucose_pct [%]` from the coordinates' `units`, and the title
  `temperature_c = 31 [°C]`. At 31 °C, 0.1 % glucose keeps rising to 0.78 after the other
  three level off at 0.66–0.68.
- Step 4: see `experiment/metadata.yml`.
- Step 5: see `journal-entry.md`.
- Step 6: the commit holds the notebook, `metadata.yml`, `journal.md` and the two files in
  `data/processed/`, which changed because they now hold all four workbooks and, in the
  netCDF file, more attributes.

## Skills covered

Each M6 skill, with the exercise step that practises it:

- clean tabular data with pandas — EX1 2 (keep and rename columns, time as whole
  seconds)
- filter and select data — EX1 1 (one column of `table`), EX1 2 (select columns), EX2 1
  and EX3 3 (select by labels, drop missing values)
- group and aggregate data — EX1 3 (highest optical density per glucose concentration and
  temperature)
- merge tables — EX1 2 (each sheet with `conditions.csv`)
- create labelled arrays with xarray — EX2 1, EX3 1 (a third dimension)
- attach metadata as attributes — EX2 1 (long name, unit of time), EX2 2 (source,
  creators, licence, units), EX3 2 (the gaps, the unit of `glucose_pct`)
- save data together with metadata — EX2 2 and EX3 2 (netCDF), EX3 3 (the attributes and
  labels come back from the file)

Requirements from earlier modules used here: read files with pandas (EX1 1), write files
with pandas (EX1 2), lists and dictionaries (EX1 1–2: `sheets` and its keys, `WORKBOOKS`
in EX3 1), loops (EX1 2), numpy arrays (the values of `growth_av`), plots with matplotlib
(EX2 1, EX3 3, through xarray), prompt an LLM for code (EX1 2–3, EX2 2, EX3 2–3), commit an
experiment entry (EX1 4, EX2 4, EX3 6).
