"""Summarise one run of a DIA-NN protein table: how many proteins it quantified, and which
are the most abundant.

Run it in a terminal from the experiment folder, for example:

    python code/protein_summary.py 190925_Elena_0022
    python code/protein_summary.py --help

The default values come from workflow.toml in the experiment folder. An option given on
the command line replaces them.
"""

import argparse
import tomllib
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# The experiment folder, one level above this file in code/. Paths in workflow.toml are
# relative to it, so the script finds its files from whichever folder you run it.
EXPERIMENT = Path(__file__).resolve().parent.parent
CONFIG = EXPERIMENT / "workflow.toml"

# DIA-NN writes six columns about each protein, then one column of intensities per run
ANNOTATION_COLUMNS = 6


def read_runs(path):
    """Read a DIA-NN protein table (pg_matrix.tsv).

    Returns the annotation (protein group, names, genes, ...) and the intensities, one
    column per run. A run's column is named after its raw file without folder and
    extension, for example 190925_Elena_0022.
    """
    table = pd.read_csv(path, sep="\t")
    annotation = table.iloc[:, :ANNOTATION_COLUMNS]
    intensities = table.iloc[:, ANNOTATION_COLUMNS:]
    intensities.columns = [column.split("\\")[-1].removesuffix(".raw")
                           for column in intensities.columns]
    return annotation, intensities


def top_proteins(annotation, intensities, run, top):
    """Summarise one run.

    Returns the `top` most abundant proteins of `run` as a table, the number of proteins
    the run quantified, and their median log2 intensity.
    """
    values = intensities[run].dropna()   # a protein not quantified in this run is empty
    table = annotation.loc[values.index, ["Protein.Group", "Genes"]].copy()
    table["intensity"] = values
    table["log2_intensity"] = np.log2(values).round(2)
    table = table.sort_values("intensity", ascending=False).head(top)
    return table, len(values), float(np.log2(values).median())


def plot_intensities(intensities, run, path):
    """Save a histogram of the log2 intensities of one run to `path`."""
    figure, axes = plt.subplots()
    axes.hist(np.log2(intensities[run].dropna()), bins=40)
    axes.set_xlabel("log2 intensity")
    axes.set_ylabel("number of proteins")
    axes.set_title(run)
    figure.savefig(path, dpi=100, bbox_inches="tight")
    plt.close(figure)


def main():
    with open(CONFIG, "rb") as file:
        config = tomllib.load(file)

    # The command-line options. argparse builds the text of --help from the help strings.
    parser = argparse.ArgumentParser(
        description="Summarise one run of a DIA-NN protein table.")
    parser.add_argument("run", help="the run to summarise, for example 190925_Elena_0022")
    parser.add_argument("--input", help="the protein table, relative to the folder you run "
                        "the script from (default: input in workflow.toml)")
    parser.add_argument("--top", type=int,
                        help="how many proteins to list (default: top in workflow.toml)")
    # your task: the option --plot
    args = parser.parse_args()

    # An option that was not given is None: then the value from workflow.toml applies
    if args.input is None:
        input_file = EXPERIMENT / config["input"]
    else:
        input_file = Path(args.input)
    if args.top is None:
        top = config["top"]
    else:
        top = args.top

    annotation, intensities = read_runs(input_file)
    if args.run not in intensities.columns:
        parser.error(f"{input_file.name} has no run {args.run}. "
                     f"Its runs are: {', '.join(intensities.columns)}")

    table, quantified, median = top_proteins(annotation, intensities, args.run, top)
    print(f"{args.run}: {quantified} proteins quantified, median log2 intensity {median:.2f}")
    print(table.to_string(index=False))

    tables = EXPERIMENT / config["tables"]
    tables.mkdir(parents=True, exist_ok=True)
    output = tables / f"{args.run}-top-proteins.csv"
    table.to_csv(output, index=False)
    print(f"Wrote {output.relative_to(EXPERIMENT)}")

    # your task: if --plot is given, save the histogram with plot_intensities


# Runs main() only when the file is run as a script, not when another file imports it
if __name__ == "__main__":
    main()
