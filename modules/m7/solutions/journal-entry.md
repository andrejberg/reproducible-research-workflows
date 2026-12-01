## 2026-12-01

- M7: counted the nuclei in four sparse and four dense fields (BBBC039) with
  `count_nuclei` at the threshold 0.25: a mean of 52 nuclei in the sparse and 142 in the
  dense fields (`results/tables/nuclei-counts.csv`).
- `shared/code/image_tools.py` now holds `show_image` and `count_nuclei`. The docstring of
  `count_nuclei` lists its parameters, return value, errors and an example, and it stops
  with a `ValueError` for a threshold outside 0–1.
- Next step: nuclei that touch count as one object, so the dense fields are undercounted;
  try splitting touching nuclei before comparing the sets.
