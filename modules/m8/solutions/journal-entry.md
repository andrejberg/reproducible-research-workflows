## 2026-12-01

- M8: turned `top_proteins.ipynb` into the script `code/top_proteins.py`, which takes the
  run from the command line. `code/protein_summary.py` now has the option
  `--exclude-contaminants`: run `190925_Elena_0027` quantifies 2606 proteins without
  contaminants.
- `shared/code/fetch_record.py` fetches files of a Zenodo record into `shared/data/`, with
  a checksum check and a README with the credit. I fetched `jnpl3.pg_matrix.tsv` from
  record 18300074 and summarised run `240816_Mikko_0003` with
  `protein_summary.py --input`: 2667 proteins.
- Transfer: my notebook that fits the growth curves of one plate reader export would
  become a script `fit_plate.py <export file>`, with the options `--blank-wells` and
  `--output`, the wavelength and the time unit as options with default values, and one
  table of growth rates per plate as output.
