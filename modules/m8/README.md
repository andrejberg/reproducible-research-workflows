# M8 – How do I turn a notebook into a workflow?

You turn a notebook that summarises one proteomics run into a script that runs in the
terminal, learn how a script reads its command-line options, and use a shared script that
fetches data from a repository by its record number.

You leave with scripts that anyone in your project can run on new data with one command,
and that explain their own use with `--help`.

## Before you start

1. In `experiments/2026-11-12_microvessel-proteins/`, open `code/top_proteins.ipynb`. EX1
   is in its markdown cells, and below. EX2 and EX3 work in the terminal and in scripts:
   their instructions are only here.
2. Open [GWDG Chat AI](https://chat-ai.academiccloud.de) in a second browser tab, or
   another chat service you use. You copy code from a script into the chat, and the
   answer back into the script.

A script runs from top to bottom in the terminal, without a notebook. What it should work
on, such as a run or a file, it takes from the command line: `python <script> <arguments>`.

When you work with the LLM:

- Put only public or made-up data into an LLM. The protein table is published, and you
  paste only code.
- Say what you have and what you want: paste the lines you want changed and say that they
  are part of a Python script. The chat runs no code, so it knows only what you paste.
- The LLM gives different code each time, and other services give different code again.
  Judge it by its result, which you check yourself.

## EX1: From notebook to script (15 min, on your own)

You want the same summary for every run, without opening the notebook and changing a cell
each time. Turn the notebook into a script that runs in the terminal and takes the run as
an argument.

1. Run the code cells from the top, one by one (Shift + Enter). You should see
   `3030 proteins, 8 runs: …`, then
   `190925_Elena_0022: 1904 proteins quantified, median log2 intensity 16.57`, a table of
   ten proteins and `Wrote ../results/tables/190925_Elena_0022-top-proteins.csv`. Save the
   notebook (Ctrl + S).
2. Open a terminal (File → New → Terminal) and turn the notebook into a script:

   ```bash
   cd ~/work/rrw-workshop/experiments/2026-11-12_microvessel-proteins/code
   jupyter nbconvert --to script top_proteins.ipynb
   python top_proteins.py
   ```
   <br>
   The second command writes `top_proteins.py` next to the notebook, and the third runs it
   from top to bottom. You should see the same lines as in step 1, but no table: in a
   script, only `print` shows something.
3. Open `top_proteins.py` in the file browser. Copy the lines from
   `# The run to summarise` to `TOP = 10` into the chat and ask, for example:

   > In my Python script, `RUN` is fixed. Change these lines so that the script takes the
   > run from the command line with `sys.argv`, as in
   > `python top_proteins.py 190925_Elena_0027`.

   Replace the lines in `top_proteins.py` with the answer, save the file (Ctrl + S) and
   run `python top_proteins.py 190925_Elena_0027` in the terminal. You should see
   `190925_Elena_0027: 2630 proteins quantified, median log2 intensity 15.26`, and a
   second table in `results/tables/`.
4. Open the Git panel. It should list `top_proteins.ipynb` as changed, and
   `top_proteins.py` and the two tables as untracked. Stage them all, write a short
   message, for example `turn the notebook into a script`, and commit.

## EX2: Command-line options (20 min, in groups of up to four)

A colleague wrote the same summary as a script with options, `code/protein_summary.py`.
Options change what a script does without editing it, and its help text tells others how to
use it. Find out how the script reads its options, and add one.

1. In the terminal, go to the experiment folder and ask the script for its help:

   ```bash
   cd ~/work/rrw-workshop/experiments/2026-11-12_microvessel-proteins
   python code/protein_summary.py --help
   ```
   <br>
   You should see a usage line and three entries: `run`, `--input` and `--top`. Open
   `code/protein_summary.py` and find the line `parser.add_argument` of each entry in
   `main()`: `--help` shows the text after `help=`.
2. Run `python code/protein_summary.py 190925_Elena_0027`, then the same command with
   `--top 3` at the end. The first lists ten proteins, the value `top` in `workflow.toml`;
   the second lists three. Find the lines `if args.top is None:` in `main()`: an option
   you do not give is `None`, and then the value from `workflow.toml` applies. Then try the
   run `Elena_27`: which `if` gives you the list of runs?
3. Rows whose `Protein.Group` starts with `Cont_` are contaminants, such as trypsin from
   the sample preparation, not proteins of the mouse. Copy the function `main()` into the
   chat and ask, for example:

   > In this Python script, replace the line
   > `# your task: the option --exclude-contaminants` with a flag `--exclude-contaminants`
   > for argparse, with a help string. Replace the line
   > `# your task: if --exclude-contaminants is given, drop the contaminants` with an `if`
   > that drops the rows of `annotation` and `intensities` whose `Protein.Group` starts
   > with `Cont_` when the flag is given.

   Paste the new lines in place of the two `# your task` lines and save the file
   (Ctrl + S). Run `--help` again: you should see the new entry. Then run
   `python code/protein_summary.py 190925_Elena_0027 --top 3 --exclude-contaminants`:
   you should see `2606 proteins quantified` and no `Cont_` in the table.
4. At its end, the script runs `main()` only behind `if __name__ == "__main__":`. Find out
   why. Run

   ```bash
   cd code
   python -c "import protein_summary"
   ```
   <br>
   Nothing happens: importing reads the functions but runs nothing. Now replace the last
   two lines of the script with `main()` alone, save, and run the import again. You should
   see `error: the following arguments are required: run`: the import ran the whole
   script. Put the two lines back, save, and run `cd ..`. In your group, discuss: when
   would another script or notebook import `read_runs` from this file?
5. Open the Git panel. It should list `protein_summary.py` and
   `190925_Elena_0027-top-proteins.csv` as changed. Stage them, write a short message,
   for example `add the option --exclude-contaminants`, and commit.

## EX3: Fetch data with a shared script (30 min, homework)

The same repository record holds a second protein table of the same format, from JNPL3
mice, a model of tauopathy. Fetch it with a script in `shared/code/` that every experiment
of your project can use, and summarise one of its runs with `protein_summary.py`.

1. In the terminal, go to the project folder and try the script:

   ```bash
   cd ~/work/rrw-workshop
   python shared/code/fetch_record.py 18300074 --list
   ```
   <br>
   You should see `error: unrecognized arguments: 18300074`. This error is expected: the
   script does not define its argument yet. Open `shared/code/fetch_record.py`: `main()`
   uses `args.record_id` and `args.file`, but the parser has neither.
2. Replace the two `# your task` lines with an argument `record_id` and an option
   `--file`, each with a help string. The line for `--list` below them shows how; ask the
   LLM if you like. Run `python shared/code/fetch_record.py --help`: both are listed. Run
   the command from step 1 again: you should see the record's title and three files.
3. Fetch the JNPL3 table:

   ```bash
   python shared/code/fetch_record.py 18300074 --file jnpl3.pg_matrix.tsv
   ```
   <br>
   You should see `jnpl3.pg_matrix.tsv: downloaded`. Run it again: you should see
   `present`, and nothing is downloaded. Open `shared/data/zenodo-18300074/README.md`: the
   script wrote the record's DOI, creators and licence next to the data.
4. Summarise a run of the new table:

   ```bash
   cd experiments/2026-11-12_microvessel-proteins
   python code/protein_summary.py 240816_Mikko_0003 --input ../../shared/data/zenodo-18300074/raw/jnpl3.pg_matrix.tsv --exclude-contaminants
   ```
   <br>
   You should see `240816_Mikko_0003: 2667 proteins quantified` and a new table
   in `results/tables/`.
5. In the experiment's `README.md`, under "Reproducing this experiment", write the
   commands of steps 3 and 4, so that a colleague can repeat them. In `metadata.yml`, list
   the tables under `outputs`, and fill in `date_started`, `author` and `status`.
6. Add an entry for today at the top of `journal.md` (in `work/rrw-workshop/`): what the
   two scripts do, and one notebook of your own research that you would turn into a
   script, with its input, its options and its outputs.
7. Open the Git panel. It should list `shared/code/fetch_record.py`, `README.md`,
   `metadata.yml` and `journal.md` as changed, and the new table and the files in
   `shared/data/zenodo-18300074/` as untracked. Stage them all, write a short message, for
   example `fetch the JNPL3 table and summarise one run`, and commit.

## Solutions

A reference solution for all three exercises is in `~/modules/m8/solutions/`. Its
`README.md` gives the results that do not depend on the LLM and the answers step by step;
`experiment/` shows the completed experiment files, `shared/` the completed
`fetch_record.py`, and `journal-entry.md` a journal entry. Try the exercise first, then
compare.

## Data credit

The protein tables are `5xfad.pg_matrix.tsv` and `jnpl3.pg_matrix.tsv` from "R workflow
for 'Distinct differences in the membrane proteomic changes in the brain microvasculature
of mouse models of tauopathy and amyloid-β pathology'" by Jooseppi Hyvärinen, published on
Zenodo under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/):
<https://doi.org/10.5281/zenodo.18300074>. See the experiment's README.
