# M8 reference solution

The exercises are in `modules/m8/README.md` (in your project:
`work/rrw-workshop/M8_INSTRUCTIONS.md`). This folder shows what a complete answer looks
like:

- `experiment/` — the files of
  `work/rrw-workshop/experiments/2026-11-12_microvessel-proteins/` that change in a
  complete experiment: `code/top_proteins.py` (the notebook as a script that takes the run
  from the command line, from EX1), `code/protein_summary.py` (with the option
  `--exclude-contaminants`, from EX2), `README.md` (results and how to reproduce them) and
  `metadata.yml` (inputs, code, outputs, author, dates, status, from EX3). The protein
  table and the tables in `results/tables/` are not included: the setup downloads the
  table, and the scripts write the rest.
- `shared/` — the completed `work/rrw-workshop/shared/code/fetch_record.py`, with the
  argument `record_id` and the option `--file`, from EX3.
- `journal-entry.md` — the entry at the top of `work/rrw-workshop/journal.md`, from EX3.

To run the solution, copy `experiment/` over the experiment folder and `shared/` over the
project's `shared/` folder, then run the commands under "Reproducing this experiment" in
the experiment's `README.md`. Names and dates in the solution (author, `2026-12-01`) are
examples. The LLM writes different code each time; the results below do not depend on it.

## Results that do not depend on the LLM

- `5xfad.pg_matrix.tsv` holds 3030 protein groups and 8 runs, `190925_Elena_0022` to
  `190925_Elena_0031`. Each run quantifies 1904 to 2630 of them.
- `190925_Elena_0022`: 1904 proteins quantified, median log2 intensity 16.57.
- `190925_Elena_0027`: 2630 proteins quantified, median log2 intensity 15.26. Without
  contaminants: 2606 proteins, median log2 intensity 15.23, and the three most abundant are
  Plp1, Tuba1a and Atp1b1.
- `jnpl3.pg_matrix.tsv` holds 3284 protein groups and 12 runs. `240816_Mikko_0003`
  without contaminants: 2667 proteins quantified, median log2 intensity 16.72, Plp1 first.

## EX1: From notebook to script

- Step 1: the notebook writes `results/tables/190925_Elena_0022-top-proteins.csv`. Saving
  it with its outputs is what makes the Git panel list it as changed in step 4.
- Step 2: `jupyter nbconvert --to script` writes every code cell into `top_proteins.py`,
  one after the other, each under a line `# In[ ]:`, and every markdown cell as comments.
  A script shows only what it prints: the last line of the cell `# The most abundant
  proteins of the run`, `top_proteins`, shows the table in a notebook and nothing in a
  script.
- Step 3: `sys.argv` is the list of words on the command line, `sys.argv[0]` the name of
  the script and `sys.argv[1]` the first argument, so `RUN = sys.argv[1]`. Without an
  argument, `sys.argv[1]` stops with an `IndexError`; the solution checks the length first
  and says what is missing. The script reads `../data/raw/`, relative to the folder it runs
  in, so it works only when you run it in `code/`.
- Step 4: the commit holds the notebook, the script and the two tables.

## EX2: Command-line options

- Step 1: `argparse` builds the usage line and the help from the calls to
  `parser.add_argument`. `run` has no dashes, so it is a positional argument and required;
  `--input` and `--top` are options. The script finds `workflow.toml` and its paths from
  its own location (`Path(__file__)`), so it runs from any folder; the commands run it from
  the experiment folder.
- Step 2: an option that is not given is `None`, so `if args.top is None:` takes `top`
  from `workflow.toml`, and `else:` takes the value given. `workflow.toml` holds the
  settings that stay the same between runs; the command line holds what changes from run
  to run. The run `Elena_27` is not a column of the table: the `if args.run not in
  intensities.columns:` stops the script with `parser.error` and lists the runs.
- Step 3: `action="store_true"` makes a flag: it is `False` unless it is given, and takes
  no value. argparse turns the dashes of `--exclude-contaminants` into underscores, so the
  script reads `args.exclude_contaminants`. The `if` keeps the rows whose `Protein.Group`
  does not start with `Cont_` (`~` means "not"). Run `190925_Elena_0027` loses 24
  contaminants, among them four of its ten most abundant protein groups.
- Step 4: a file run as a script has the name `__main__`; a file that is imported has its
  own name, `protein_summary`. Behind the gate, `import protein_summary` only defines the
  functions, so a notebook or another script can use `read_runs` and `top_proteins`
  without running the summary. Without the gate, the import runs `main()`, and argparse
  stops because the import gave no run.
- Step 5: the commit holds the script and the table written in step 3.

## EX3: Fetch data with a shared script

- Step 1: argparse stops at a word that no `add_argument` defines.
- Step 2: `parser.add_argument("record_id", help=…)` and `parser.add_argument("--file",
  help=…)`. `--file` has no default, so it is `None` when it is not given, and the script
  then fetches every file of the record.
- Step 3: the script asks the Zenodo API for record 18300074, checks the MD5 of
  `jnpl3.pg_matrix.tsv` against the record and saves it only if it matches. A second run
  finds the file, checks it and downloads nothing. The data lives in the project's
  `shared/data/`, not in one experiment, so every experiment can use it, and its
  `README.md` keeps the credit with it.
- Step 4: `--input` replaces the table from `workflow.toml` for this one run; the other
  settings still come from `workflow.toml`. The same script works on new data of the same
  format without a change.
- Steps 5 and 6: see `experiment/README.md`, `experiment/metadata.yml` and
  `journal-entry.md`.
- Step 7: the commit holds the completed shared script, the fetched table with its
  `README.md`, the new table and the documentation.

## Skills covered

Each M8 skill, with the exercise step that practises it:

- convert a notebook to a script — EX1 2 (`jupyter nbconvert --to script`), EX1 3 (a fixed
  value becomes a command-line argument)
- run a script from the terminal — EX1 2 and 3, EX2 1 to 4, EX3 1 to 4
- pass parameters via configuration file or command line — EX1 3 (`sys.argv`), EX2 1 and 2
  (`argparse`, the help text, defaults from `workflow.toml`), EX2 3 (a flag), EX3 2 and 4
  (`record_id`, `--file`, `--input`)
- process new input files automatically — EX3 3 (the script fetches only what is missing
  and checks it), EX3 4 (the same script summarises a new table of the same format)
- document a workflow in a README — EX2 1 (the help text documents the script), EX3 5 (the
  commands under "Reproducing this experiment")
- plan the transfer to an own project — EX3 6 (a notebook of your own research as a
  script, with its input, options and outputs)

EX2 4 also practises the gate `if __name__ == "__main__":`.

Requirements from earlier modules used here: define functions (the functions of
`protein_summary.py` and `fetch_record.py`), import an own module (EX2 4), use relative
paths (EX1 2 and 3, EX3 4), read CSV and text files with pandas (`read_runs`), write files
with pandas (the tables), use the JupyterLab terminal (EX1 to EX3), create an experiment
entry and write a README (EX3 5), commit an experiment entry (the last step of each
exercise), fetch data from a repository via API and verify a download by checksum (EX3 3).
