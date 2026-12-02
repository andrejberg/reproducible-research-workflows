"""Summarise one run of a DIA-NN protein table: how many proteins it quantified, and which
are the most abundant.

Run it in a terminal from the experiment folder, for example:

    python code/protein_summary.py 190925_Elena_0022
    python code/protein_summary.py --help

The options --input and --top have default values in the parser. An option given on the
command line replaces its default.
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

# The experiment folder, one level above this file in code/. The default paths start from
# it, so the script finds its files from whichever folder you run it.
EXPERIMENT = Path(__file__).resolve().parent.parent
TABLES = EXPERIMENT / "results" / "tables"   # where the tables go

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


def main():
    # The command-line options. argparse builds the text of --help from the help strings.
    # An option that is not given takes the value after default=.
    parser = argparse.ArgumentParser(
        description="Summarise one run of a DIA-NN protein table.")
    parser.add_argument("run", help="the run to summarise, for example 190925_Elena_0022")
    parser.add_argument("--input", default=EXPERIMENT / "data/raw/5xfad.pg_matrix.tsv",
                        help="the protein table, relative to the folder you run the script "
                        "from (default: data/raw/5xfad.pg_matrix.tsv in the experiment folder)")
    parser.add_argument("--top", type=int, default=10,
                        help="how many proteins to list (default: 10)")
    parser.add_argument("--exclude-contaminants", action="store_true",
                        help="leave out contaminants, the protein groups that start with Cont_")
    args = parser.parse_args()

    input_file = Path(args.input)
    annotation, intensities = read_runs(input_file)
    if args.run not in intensities.columns:
        parser.error(f"{input_file.name} has no run {args.run}. "
                     f"Its runs are: {', '.join(intensities.columns)}")

    # A flag is False unless it is given: then drop the contaminants before the summary
    if args.exclude_contaminants:
        keep = ~annotation["Protein.Group"].str.startswith("Cont_")
        annotation = annotation[keep]
        intensities = intensities[keep]

    table, quantified, median = top_proteins(annotation, intensities, args.run, args.top)
    print(f"{args.run}: {quantified} proteins quantified, median log2 intensity {median:.2f}")
    print(table.to_string(index=False))

    TABLES.mkdir(parents=True, exist_ok=True)
    output = TABLES / f"{args.run}-top-proteins.csv"
    table.to_csv(output, index=False)
    print(f"Wrote {output.relative_to(EXPERIMENT)}")


# Runs main() only when the file is run as a script, not when another file imports it
if __name__ == "__main__":
    main()
