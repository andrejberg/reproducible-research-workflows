#!/usr/bin/env python
# coding: utf-8

# # The most abundant proteins in one run
# 
# This notebook reads the protein table `../data/raw/5xfad.pg_matrix.tsv`, which DIA-NN wrote
# for eight runs, summarises one run (how many proteins it quantified, and which are the most
# abundant), and writes the most abundant proteins to `../results/tables/`.

# In[ ]:


# Import the modules: pathlib for paths, numpy for numbers, pandas for tables
from pathlib import Path

import numpy as np
import pandas as pd


# In[ ]:


# Paths, relative to this notebook in code/
RAW = Path("../data/raw")            # data as it came from its source: never changed
TABLES = Path("../results/tables")   # tables computed from the data


# ## EX1: From notebook to script (15 min, on your own)
# 
# You want the same summary for every run, without opening the notebook and changing a cell
# each time. Turn the notebook into a script that runs in the terminal and takes the run as
# an argument.
# 
# 1. Run the code cells from the top, one by one (Shift + Enter). You should see
#    `3030 proteins, 8 runs: …`, then
#    `190925_Elena_0022: 1904 proteins quantified, median log2 intensity 16.57`, a table of
#    ten proteins and `Wrote ../results/tables/190925_Elena_0022-top-proteins.csv`. Save the
#    notebook (Ctrl + S).
# 2. Open a terminal (File → New → Terminal) and turn the notebook into a script:
# 
#    ```bash
#    cd ~/work/rrw-workshop/experiments/2026-11-12_microvessel-proteins/code
#    jupyter nbconvert --to script top_proteins.ipynb
#    python top_proteins.py
#    ```
#    <br>
#    The second command writes `top_proteins.py` next to the notebook, and the third runs it
#    from top to bottom. You should see the same lines as in step 1, but no table: in a
#    script, only `print` shows something.
# 3. Open `top_proteins.py` in the file browser. Copy the lines from
#    `# The run to summarise` to `TOP = 10` into the chat and ask, for example:
# 
#    > In my Python script, `RUN` is fixed. Change these lines so that the script takes the
#    > run from the command line with `sys.argv`, as in
#    > `python top_proteins.py 190925_Elena_0027`.
# 
#    Replace the lines in `top_proteins.py` with the answer, save the file (Ctrl + S) and
#    run `python top_proteins.py 190925_Elena_0027` in the terminal. You should see
#    `190925_Elena_0027: 2630 proteins quantified, median log2 intensity 15.26`, and a
#    second table in `results/tables/`.
# 4. Open the Git panel. It should list `top_proteins.ipynb` as changed, and
#    `top_proteins.py` and the two tables as untracked. Stage them all, write a short
#    message, for example `turn the notebook into a script`, and commit.

# In[ ]:


# The run to summarise, from the command line: python top_proteins.py <run>
# sys.argv is the list of words on the command line; sys.argv[0] is the script's name
import sys

if len(sys.argv) < 2:
    sys.exit("Give the run to summarise, for example: python top_proteins.py 190925_Elena_0027")
RUN = sys.argv[1]
TOP = 10


# In[ ]:


# Read the protein table: six columns about each protein, then one column of intensities
# per run, named after the run's raw file, such as C:\Users\...\190925_Elena_0022.raw
table = pd.read_csv(RAW / "5xfad.pg_matrix.tsv", sep="\t")
annotation = table.iloc[:, :6]
intensities = table.iloc[:, 6:]

# Keep only the file name without folder and extension as the run's name
intensities.columns = [column.split("\\")[-1].removesuffix(".raw") for column in intensities.columns]
print(f"{len(table)} proteins, {intensities.shape[1]} runs: {', '.join(intensities.columns)}")


# In[ ]:


# Summarise the run: a protein that the run did not quantify has no value (NaN)
values = intensities[RUN].dropna()
print(f"{RUN}: {len(values)} proteins quantified, median log2 intensity {np.log2(values).median():.2f}")


# In[ ]:


# The most abundant proteins of the run
top_proteins = annotation.loc[values.index, ["Protein.Group", "Genes"]].copy()
top_proteins["intensity"] = values
top_proteins["log2_intensity"] = np.log2(values).round(2)
top_proteins = top_proteins.sort_values("intensity", ascending=False).head(TOP)
top_proteins


# In[ ]:


# Write the table to the results
TABLES.mkdir(parents=True, exist_ok=True)
top_proteins.to_csv(TABLES / f"{RUN}-top-proteins.csv", index=False)
print(f"Wrote {TABLES / f'{RUN}-top-proteins.csv'}")

