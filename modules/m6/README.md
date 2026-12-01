# M6 – How do I handle tables and metadata?

You clean and combine the growth curves of *E. coli* at 1 % glucose into one table,
compare the temperatures, and store the curves as a labelled array that carries its
source, units and licence. In the homework, you do the same for all four glucose
workbooks.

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

The 1 % glucose workbook holds nine growth curves, one sheet per temperature, and the
sheets do not all have the same columns. Combine them into one clean table that gives each
reading its glucose concentration and temperature, so that you can compare the
temperatures at once.

1. Run the code cells above one by one (Shift + Enter) and read their comments. You should
   see `9 sheets`, one sheet as a pandas table, its columns, one column and its highest
   value, the columns of each sheet, and `conditions`. The columns differ: the temperature
   is `T° 600` or `T° Read 1:600`, the wells have different numbers, and sheet `41_1%n`
   has an extra column, `A10bl`.
2. Copy the cells `# Paths` and `# Read every sheet …` and `# Read the conditions:` into the chat and ask for the
   cleaning, for example:

   > `sheets` is a dictionary of pandas tables with keys `(workbook, sheet)`. For each
   > table, keep only `tcultivo (min)` and `Average`, renamed to `time_minutes` and `growth_av`; add
   > `time_s`, the culture time in seconds as a whole number (integer); merge in
   > `glucose_pct` and `temperature_c` from the row of `conditions` with the same
   > `workbook` and `sheet`. Combine all tables into one table `growth`, print its shape,
   > and write it to `PROCESSED` as `ecoli-growth-glucose-combined.csv`. Create
   > `PROCESSED` if it is missing.

   Run it in the cell `# your task: clean and combine …`. You should see `(2601, 5)`:
   9 sheets of 289 readings. A whole number of seconds is an exact label for a time;
   minutes or hours with decimals, such as 4.716666, are not. After running it find
   `ecoli-growth-glucose-combined.csv` and open it to check the result.
3. Ask for the comparison, for example:

   > Group `growth` by `glucose_pct` and `temperature_c` and show the highest `growth_av`
   > of each group as a table with one row per glucose concentration and one column per
   > temperature.

   Run it in the cell `# your task: compare …`. `groupby` splits the table into one group
   per condition, and `max` takes the highest value of each group. You should see a table
   of 1 row and 9 columns: the highest optical density at each temperature.
4. Save the notebook (Ctrl + S) and open the Git panel. It should list
   `glucose_tables.ipynb` as changed, and `ecoli-growth-glucose-combined.csv` as
   untracked. Stage them all, write a short message, for example
   `combine the glucose tables`, and commit.

## EX2: Store data with its metadata (20 min, in groups of up to four)

A CSV file keeps the numbers, but not what they mean: the units, the source and the
licence get lost when the file is passed on. Store the growth curves in a file that
carries this metadata, and discuss what is still missing.

1. Run the three cells below this one and read their comments. The first turns `growth`
   into the labelled array `growth_av`: you should see its dimensions `temperature_c: 9`
   and `time_s: 1157`. The sheets started at different seconds, so most times have a
   reading at only some of the temperatures. The other places in the array hold `nan`
   (not a number), a missing value. A labelled array names its dimensions and their
   values, so the second cell selects the curve at 31 °C by its label, not by position,
   drops the missing values and plots it. The third gives the array and its time two
   attributes and plots the curve again: the axis labels now come from the attributes.
2. Ask the LLM for the rest of the metadata and the file, for example:

   > `growth_av` is an xarray DataArray with the dimensions `temperature_c` and
   > `time_s`. Give it the attributes `source`
   > "https://doi.org/10.5281/zenodo.19416053", `licence` "CC-BY-4.0" and `creators`
   > "María Isabel González Siso, Manuel Becerra, Daniel Torrecilla, Ana-María Díaz-Díaz,
   > Jorge López-Beceiro, Ramón Artiaga". Give `temperature_c` the attribute `units`
   > "°C". Save `growth_av` to `PROCESSED` as the netCDF file `ecoli-growth-glucose.nc`.
   > Then load it again with `xr.load_dataarray` as `saved` and print the attributes of
   > `saved` and of its coordinates.

   Run it in the cell `# your task: metadata and netCDF file`. netCDF is an open file
   format for labelled arrays that stores the attributes with the data. You should see
   `long_name` and the attributes you added, and a unit for each of the two
   coordinates. If you get an error about `netCDF4` or `h5netcdf`, ask the LLM to use
   `engine="scipy"`: the lab writes netCDF with scipy.
3. In your group, discuss: what would a colleague need to know to reuse
   `ecoli-growth-glucose.nc`, and what does its source not say? Look at the columns in
   EX1 step 1 and at the record <https://doi.org/10.5281/zenodo.19416053>. Write your list
   under "Observations and interpretation" in the experiment's `README.md`.
4. Save the notebook and open the Git panel. It should list `glucose_tables.ipynb` and
   `README.md` as changed, and `ecoli-growth-glucose.nc` as untracked. Stage them all,
   write a short message, for example `store the growth curves with their metadata`, and
   commit.

## EX3: Combine all workbooks and record the gaps (30 min, homework)

So far you have looked at one glucose concentration. Compare all four, and record in the
file what the source leaves out, so that nobody fills the gaps with guesses later.

1. In the cell `# Read every sheet …`, list all four workbooks in `WORKBOOKS`:

   ```python
   WORKBOOKS = ["Repo0·1pct.xlsx", "Repo0·5pct.xlsx", "Repo1pct.xlsx", "Repo2pct.xlsx"]
   ```
   <br>

   Each temperature and time now has a reading for four glucose concentrations, so the
   labelled array needs `glucose_pct` as a third dimension. In the cell
   `# Turn the table into a labelled array …`, add it to the list:

   ```python
   growth_av = growth.set_index(["glucose_pct", "temperature_c", "time_s"])["growth_av"].to_xarray()
   ```
   <br>

   Then run the whole notebook again (Run → Restart Kernel and Run All Cells). Your code
   from EX1 and EX2 now works on all four workbooks: you should see `36 sheets`,
   `(10404, 5)`, a table of 4 rows and 9 columns, `glucose_pct: 4` in `growth_av`, and
   four curves in each plot at 31 °C. At 31 °C the four sheets started at the same second,
   so their curves share one time axis.
2. Ask the LLM to add the gaps from your EX2 list as attributes, for example:

   > Add the attributes `strain`, `medium`, `wavelength` and `blank_correction` to the
   > xarray DataArray `growth_av`, each with the value "not stated in the source", give
   > its coordinate `glucose_pct` the attribute `units` "%", and save it again to
   > `PROCESSED` as `ecoli-growth-glucose.nc`.

   Run it in the cell `# your task: record the gaps`. Use the names of the gaps your group
   found.
3. Ask for a check, for example:

   > Load `PROCESSED / "ecoli-growth-glucose.nc"` with `xr.load_dataarray` as `check`,
   > print its attributes, then select 31 °C, drop the missing times with
   > `.dropna("time_s")` and plot the four glucose concentrations as lines over `time_s`
   > with xarray's `.plot.line()`.

   Run it in the cell `# your task: check …`. You should see your gap attributes among
   the attributes, and four growth curves whose y axis reads
   "optical density, mean of eight wells", whose x axis reads `time_s [s]` and whose
   legend is titled `glucose_pct [%]`: xarray labels the plot from the attributes stored
   in the file.
4. In `metadata.yml`, list `ecoli-growth-glucose-combined.csv` and
   `ecoli-growth-glucose.nc` under `outputs`, add `code/glucose_tables.ipynb` under
   `provenance` `raw_to_processed`, and fill in `date_started`, `author` and `status`.
5. Add an entry for today at the top of `journal.md` (in `work/rrw-workshop/`): what you
   stored and which gaps you recorded.
6. Save the notebook and open the Git panel. It should list `glucose_tables.ipynb`,
   `metadata.yml`, `journal.md`, `ecoli-growth-glucose-combined.csv` and
   `ecoli-growth-glucose.nc` as changed. Write a short message, for example
   `combine all workbooks and record the gaps`, and commit.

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
