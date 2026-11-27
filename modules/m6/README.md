# M6 – How do I handle tables and metadata?

You clean and combine the 36 growth curves of *E. coli* from four workbooks into one
table, compare the conditions, and store the curves as a labelled array that carries its
source, units and licence.

You leave with a data file that says what its numbers mean and where they come from, and
that records what its source does not say.

## Before you start

1. In `experiments/2026-11-10_ecoli-growth-glucose/`, open `code/glucose_tables.ipynb`.
   The exercises are in its markdown cells, and below.
2. Open [GWDG Chat AI](https://chat-ai.academiccloud.de) in a second browser tab, or
   another chat service you use. You copy code from the notebook into the chat, and the
   answer back into a notebook cell.

When you work with the LLM:

- Put only public or made-up data into an LLM. The growth curves are published, so you may
  paste them.
- Say what you have and what you want: paste the cells that define the names you use, such
  as `sheets` and `PROCESSED`, and say that you work in a Jupyter notebook. The chat runs
  no code, so it knows only what you paste.
- The LLM gives different code each time, and other services give different code again.
  Judge it by its result, which you check yourself.

## EX1: Clean and combine tables (15 min, on your own)

The four workbooks hold 36 growth curves, one sheet per glucose concentration and
temperature, and the sheets do not all have the same columns. Combine them into one clean
table, so that you can compare all conditions at once.

1. Run the first five code cells (Shift + Enter). You should see `36 sheets`, the columns
   of each sheet, and the first rows of `conditions`. The columns differ: the temperature
   is `T° 600` or `T° Read 1:600`, the wells have different numbers, and two sheets have
   an extra column, `B1bl43` and `A10bl`.
2. Copy the cells `# Paths` and `# Read every sheet …` into the chat and ask for the
   cleaning, for example:

   > `sheets` is a dictionary of pandas tables with keys `(workbook, sheet)`. For each
   > table, keep only `tcultivo (min)` and `Average`, renamed to `time_min` and `od`; add
   > `time_h`, the culture time rounded to the nearest 5 minutes, in hours; add the
   > columns `workbook` and `sheet`. Combine all tables into one table `growth`, print its
   > shape, and write it to `PROCESSED` as `ecoli-growth-glucose-combined.csv`. Create
   > `PROCESSED` if it is missing.

   Run it in the cell `# your task: clean and combine …`. You should see `(10404, 5)`:
   36 sheets of 289 readings. The sheets started a few seconds apart, so the rounding
   puts all readings on one time axis.
3. Ask for the comparison, for example:

   > Merge `growth` with the table `conditions` on `workbook` and `sheet`, and keep the
   > result as `growth`. Group it by `glucose_pct` and `temperature_c` and show the
   > highest `od` of each group as a table with one row per glucose concentration and one
   > column per temperature. Then list only the conditions whose highest `od` is above
   > 0.7.

   Run it in the cell `# your task: merge …`. You should see a table of 4 rows and 9
   columns, and three conditions above 0.7: 0.1 % glucose at 31 and 33 °C, and 2 % at
   35 °C.
4. Save the notebook (Ctrl + S) and open the Git panel. It should list
   `glucose_tables.ipynb` as changed, and `ecoli-growth-glucose-combined.csv` as
   untracked. Stage them all, write a short message, for example
   `combine the glucose tables`, and commit.

## EX2: Store data with its metadata (20 min, in groups of up to four)

A CSV file keeps the numbers, but not what they mean: the units, the source and the
licence get lost when the file is passed on. Store the growth curves in a file that
carries this metadata, and discuss what is still missing.

1. Ask the LLM for a labelled array, for example:

   > `growth` is a pandas table with the columns `glucose_pct`, `temperature_c`, `time_h`
   > and `od`. Turn `od` into an xarray DataArray `od` with the dimensions `glucose_pct`,
   > `temperature_c` and `time_h`. Give it the attributes `long_name`
   > "optical density, mean of eight wells", `source`
   > "https://doi.org/10.5281/zenodo.19416053", `licence` "CC-BY-4.0" and `creators`
   > "María Isabel González Siso, Manuel Becerra, Daniel Torrecilla, Ana-María Díaz-Díaz,
   > Jorge López-Beceiro, Ramón Artiaga". Give the coordinates the attribute `units`:
   > "%", "°C" and "h".

   Run it in the cell `# your task: labelled array …`. A labelled array names its
   dimensions and their values, so you select by glucose and temperature, not by
   position. Show `od` in the cell's last line: you should see its three dimensions, `glucose_pct: 4`, `temperature_c: 9` and
   `time_h: 289`, and its attributes.
2. Ask for the file, for example:

   > Save `od` to `PROCESSED` as the netCDF file `ecoli-growth-glucose.nc`. Then load it
   > again with `xr.load_dataarray` as `saved` and print the attributes of `saved` and of
   > its coordinates.

   Run it in the cell `# your task: save …`. netCDF is an open file format for labelled
   arrays that stores the attributes with the data. You should see the same attributes
   as in step 1. If you get an error about `netCDF4` or `h5netcdf`, ask the LLM to use
   `engine="scipy"`: the lab writes netCDF with scipy.
3. In your group, discuss: what would a colleague need to know to reuse
   `ecoli-growth-glucose.nc`, and what does its source not say? Look at the columns in
   EX1 step 1 and at the record <https://doi.org/10.5281/zenodo.19416053>. Write your list
   under "Observations and interpretation" in the experiment's `README.md`.
4. Save the notebook and open the Git panel. It should list `glucose_tables.ipynb` and
   `README.md` as changed, and `ecoli-growth-glucose.nc` as untracked. Stage them all,
   write a short message, for example `store the growth curves with their metadata`, and
   commit.

## EX3: Record what the source does not say (30 min, homework)

A colleague who opens `ecoli-growth-glucose.nc` should see what the source leaves out, so
that nobody fills the gaps with guesses later. Record the gaps in the file itself, and
check that the metadata comes along when you use one condition.

1. After a kernel restart, run all cells above this one first (Run → Run All Above
   Selected Cell).
2. Ask the LLM to add the gaps from your EX2 list as attributes, for example:

   > Add the attributes `strain`, `medium`, `wavelength` and `blank_correction` to the
   > xarray DataArray `od`, each with the value "not stated in the source", and save it
   > again to `PROCESSED` as `ecoli-growth-glucose.nc`.

   Run it in the cell `# your task: record the gaps`. Use the names of the gaps your group
   found.
3. Ask for a check, for example:

   > Load `PROCESSED / "ecoli-growth-glucose.nc"` with `xr.load_dataarray` as `check`,
   > print its attributes, then select 1 % glucose at 37 °C and plot it with xarray's
   > `.plot()`.

   Run it in the cell `# your task: check …`. You should see your gap attributes among
   the attributes, and one growth curve whose y axis reads
   "optical density, mean of eight wells" and whose x axis reads `time_h [h]`: xarray
   labels the plot from the attributes stored in the file.
4. In `metadata.yml`, list `ecoli-growth-glucose-combined.csv` and
   `ecoli-growth-glucose.nc` under `outputs`, name the notebook under `provenance`
   `raw_to_processed`, and fill in `date_started`, `author` and `status`.
5. Add an entry for today at the top of `journal.md` (in `work/rrw-workshop/`): what you
   stored and which gaps you recorded.
6. Save the notebook and open the Git panel. It should list `glucose_tables.ipynb`,
   `metadata.yml`, `journal.md` and `ecoli-growth-glucose.nc` as changed. Write a short
   message, for example `record the gaps in the source metadata`, and commit.

## Solutions

A reference solution for all three exercises is in `~/modules/m6/solutions/`. Its
`README.md` gives the results that do not depend on the LLM and the answers step by step;
`experiment/` shows the completed experiment files and `journal-entry.md` a journal entry.
Try the exercise first, then compare.

## Data credit

The growth curves are "Optical Density Data from the Growth of *Escherichia coli* at
Different Temperatures and Glucose Concentrations" by María Isabel González Siso, Manuel
Becerra, Daniel Torrecilla, Ana-María Díaz-Díaz, Jorge López-Beceiro and Ramón Artiaga,
published on Zenodo under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/):
<https://doi.org/10.5281/zenodo.19416053>. See the experiment's README.
