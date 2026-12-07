# Research project template

A reusable structure for documenting quantitative research. In the workshop,
`python ~/setup_module.py` creates your project `work/rrw-workshop/` from this template,
and each module adds its experiment to it. To start a project of your own, copy the folder
`template/` of the teaching materials (`~/template/` in the lab).

Each folder in `experiments/` is a self-contained experiment entry. It contains its own
documentation, data, code and results.

## Structure

```text
rrw-workshop/
├── README.md
├── journal.md
├── <MODULE>_INSTRUCTIONS.md
├── pyproject.toml
├── uv.lock
├── .gitignore
├── shared/
└── experiments/
```

- `journal.md` is the chronological record of the project: decisions, progress, problems
  and next steps. The newest entry comes first.
- `<MODULE>_INSTRUCTIONS.md`, for example `M1_INSTRUCTIONS.md`, holds the instructions of
  a workshop module. The setup command adds it with the module's experiment.
- `pyproject.toml` lists the packages of the software environment; `uv.lock` records the
  exact version of every package. The package manager uv writes both: never edit
  `uv.lock` by hand.
- `.gitignore` lists files Git should not track, such as Jupyter checkpoints.
- `shared/data/` holds the reference data with its source, licence and provenance.
- `shared/code/` holds functions used by more than one experiment.
- `experiments/` holds one folder per experiment.

## Experiment convention

```text
YYYY-MM-DD_experiment-name/
├── README.md
├── metadata.yml
├── data/
│   ├── raw/
│   └── processed/
├── code/
└── results/
    ├── figures/
    └── tables/
```

- `README.md` explains the experiment in human-readable form.
- `metadata.yml` records structured facts: paths, licences, environment and provenance.
- `data/raw/` holds original or copied source data. Never edit these files.
- `data/processed/` holds derived data that can be recreated from raw data and code.
- `code/` holds notebooks, scripts and configuration.
- `results/` holds generated outputs, such as figures and tables.

An experiment never reads files from another experiment. If two experiments need the same
data, each one copies it from `shared/data/` into its own `data/raw/`.

## Start a new experiment

A workshop module adds its experiment with `python ~/setup_module.py <module>`. For an
experiment of your own, copy the template experiment in a terminal, with your own date and
a short name:

```bash
cd ~/work/rrw-workshop    # in the lab; elsewhere, go to your project folder
cp -r experiments/YYYY-MM-DD_experiment-name experiments/2026-11-04_my-experiment
```

If the experiment uses data from `shared/data/`, copy it into the experiment's
`data/raw/`, for example:

```bash
cp shared/data/ecoli-growth/raw/ecoli-growth-37c-1pct.csv experiments/2026-11-04_my-experiment/data/raw/
```

Keep the folder `YYYY-MM-DD_experiment-name` unchanged, so that you can copy it again.
You can delete a `.gitkeep` file once its folder holds a real file. It only makes Git keep
the empty folder.

Then:

1. Fill in `metadata.yml`: the experiment's ID, title and date, and its inputs.
2. Write the purpose and planned method in `README.md`.
3. Put your code in `code/`. Read and write with paths relative to the notebook, such as
   `../data/raw/`.
4. Write generated outputs to `data/processed/` and `results/`, and list them in
   `metadata.yml`.
5. Record your observations and interpretation in `README.md`.
6. Add a short entry at the top of `journal.md`.
7. Commit the experiment folder and `journal.md` in Git.

## Software environment

`pyproject.toml` lists the packages this project needs, and `uv.lock` records the exact
version of each one. The package manager uv reads both and installs the same environment
on any machine. Run these commands in a terminal from this folder (in the lab:
`cd ~/work/rrw-workshop`):

```bash
uv sync                    # install the packages that uv.lock records
uv add <package>           # add a package to pyproject.toml and uv.lock, and install it
```

Commit `pyproject.toml` and `uv.lock` after every change, so that anyone can recreate the
same environment with `uv sync`. Commit results together with the code that made them
and with any change to `pyproject.toml` and `uv.lock` they need. Then every result belongs
to a commit whose `uv.lock` records the environment it ran with.

In the workshop lab, the environment is ready for you: the lab installs it at every start
and registers it as the kernel "Python (rrw-workshop)". Choose that kernel in a notebook to
run it with these packages.

### Which environment did a result run with?

The result comes from the last commit that changed its experiment. Find that commit, then
read the versions in its `uv.lock`, for example of the package python-dateutil:

```bash
git log --oneline -- experiments/<experiment>        # commits that changed it, newest first
git show <hash>:uv.lock | grep -A1 '^name = "python-dateutil"'
```

To recreate that environment, take both files from the commit and install them:

```bash
git checkout <hash> -- pyproject.toml uv.lock
uv sync
```

`git checkout HEAD -- pyproject.toml uv.lock` and `uv sync` bring back the current
environment.

## Run this project on another machine

The machine needs:

- uv, the package manager: <https://docs.astral.sh/uv/getting-started/installation/>. uv
  also installs the right Python version if the machine does not have it.
- Git, to clone the project and record your changes: <https://git-scm.com/downloads>.

Then, in a terminal, in the project folder, install the project's packages:

```bash
uv sync
```

To open the notebooks, first make the project's environment available in JupyterLab as the
kernel "Python (rrw-workshop)", the name the notebooks use. Run this once per machine:

```bash
uv run python -m ipykernel install --user --name rrw-workshop --display-name "Python (rrw-workshop)"
```

If the machine already has JupyterLab, start it as usual. If it has none, start it with
this command:

```bash
uv run --group jupyter jupyter lab
```

It installs JupyterLab into the project's environment and starts it. JupyterLab opens in
your browser. In both cases, choose the kernel "Python (rrw-workshop)" in your notebooks.

## Template licence

The template this project was made from is public domain
([CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)): use and change its
structure without giving credit. The data in `shared/data/` keeps its own licence (see
Data credit). Replace this section with your project's own licence when you share it.

## Data credit

The data in `shared/data/` is by González Siso et al., published under CC BY 4.0 at
<https://doi.org/10.5281/zenodo.19416053>. See `shared/data/ecoli-growth/README.md`.
Each experiment credits the data it uses in its own `README.md`.
