# M7 reference solution

The exercises are in `modules/m7/README.md` (in your project:
`work/rrw-workshop/M7_INSTRUCTIONS.md`). This folder shows what a complete answer looks
like:

- `experiment/` — the file of
  `work/rrw-workshop/experiments/2026-11-11_nuclei-counts/` that changes in a complete
  experiment: `code/count_nuclei.ipynb`, with one answer to each task cell. The images are
  not included: they are in the starting state, and the notebook writes
  `results/tables/nuclei-counts.csv`.
- `shared/` — the completed `work/rrw-workshop/shared/code/image_tools.py`, with
  `show_image` and `count_nuclei` after EX3.
- `journal-entry.md` — the entry at the top of `work/rrw-workshop/journal.md`, from EX3.

To run the solution, copy `experiment/` over the experiment folder and `shared/` over the
project's `shared/` folder, then run the notebook from top to bottom. Names and dates in
the solution (`2026-12-01`) are examples. The LLM writes different code each time; the
results below do not depend on it.

## Results that do not depend on the LLM

- Each image is a 16-bit TIFF of 520 × 696 pixels. Scaled to 0–1 by its brightest pixel,
  the four sparse fields have the mean intensities 0.155, 0.188, 0.145 and 0.156.
- Nuclei counted with a threshold of 0.25, per file in sorted order:

  - sparse: 50, 45, 54, 58 (mean 51.75)
  - dense: 120, 164, 140, 145 (mean 142.25)

- The number of nuclei that people marked by hand in the source (its ground truth):

  - sparse: 53, 49, 60, 62 (mean 56)
  - dense: 122, 164, 160, 152 (mean 149.5)

  The threshold counts look close, but partly because two errors cancel: nuclei that touch
  become one object (fewer objects), and tiny bright specks of a few pixels become objects
  of their own (more objects). In the first dense field, 12 objects hold more than one
  nucleus and 17 objects are smaller than 30 pixels; in the second, 27 and 39, which is why
  its count matches the ground truth of 164 exactly. In the third dense field the merges win:
  140 objects for 160 nuclei.

- Other thresholds, same order:

  - 0.2: sparse 50, 41, 52, 55; dense 115, 131, 137, 139
  - 0.35: sparse 94, 101, 80, 87; dense 203, 269, 219, 225

## EX1: Write a function

- Step 1: the cell `# Mean intensity of image 3` loads and scales the third image, but
  prints `scaled_2.mean()`, the value of the second image. Copying a block and changing
  the numbers by hand invites such a slip, and nothing warns you: the cell runs and prints
  a plausible number.
- Step 2: `mean_intensity(path)` takes the path as its parameter, does what one copy of
  the block did, and gives the mean back with `return` instead of printing it. The caller
  decides what to do with the value: print it, round it, or put it in a table. The
  docstring is the string in triple quotes right under the `def` line.
- Step 3: the loop calls the function once per file, so there is no number to change by
  hand and no slip: the third value is 0.145. `help(mean_intensity)` shows the signature
  `mean_intensity(path)` and the docstring.
- Step 4: the commit holds the notebook.

## EX2: Move a function into a module

- Step 1: `sys.path` is the list of folders where Python looks for modules to import.
  Adding `../../../shared/code`, the project's `shared/code/` seen from the notebook's
  `code/` folder, makes `image_tools.py` importable as `image_tools`. The same cell works
  in every experiment of the project, because every experiment has the same layout. The
  first dense field gives 120 objects at 0.25, while the source counts 122 nuclei.
- Step 2: `count_nuclei` needs `from scipy import ndimage` in `image_tools.py` itself: a
  module does not see the imports of the notebook. The solution's loop calls the loaded
  image `field`, so that `image` stays the dense field from step 1; if your loop uses
  `image`, it holds the last field the loop loaded, which works for EX3 as well.
- Step 3: without the restart, the import line raises `ImportError: cannot import name
  'count_nuclei'`, because Python keeps the version of `image_tools` it read first. After
  the restart, the means are 51.75 and 142.25.
- Step 4: in the second image of step 1, some objects are two nuclei that touch (12 in this
  field), and some are specks of a few pixels. A lower threshold (0.2) joins more nuclei
  into one object, so the counts drop. A higher one (0.35) breaks single nuclei into bright
  pieces, so the counts jump far above the ground truth. 0.25 comes closest for these
  images, though partly because merges and specks cancel (see the results above). The best
  value depends on the images, so the threshold is a parameter: whoever calls the function
  sets it and can see which value was used.
- Step 5: the commit holds the notebook, `shared/code/image_tools.py` and
  `nuclei-counts.csv`.

## EX3: Document a function and handle a wrong input

- Step 1: the NumPy docstring style is a common layout for docstrings in scientific
  Python: Parameters (name, type and meaning of each), Returns, Raises (the errors the
  function can raise, and when) and Examples. `help()` and JupyterLab's tooltip
  (Shift + Tab) show it. See `shared/code/image_tools.py`.
- Step 2: a threshold of 25 is a plausible number for an image that was not scaled, but
  no pixel of a scaled image is brighter than 1, so the count is 0, without any warning.
- Step 3: `if not 0 <= threshold <= 1: raise ValueError(...)` stops the function before it
  counts. The message names the allowed range and the value given, so whoever reads it
  knows what to change. In the cell, `try` runs the call, and `except ValueError as error`
  catches that one kind of error and prints its message, so the notebook goes on to the
  next cell. Without `try` … `except`, the cell would stop with the traceback; that is the
  right behaviour in a script, where nobody should carry on with a wrong count. The
  docstring lists the `ValueError` under Raises.
- Step 4: see `journal-entry.md`.
- Step 5: the commit holds the notebook, `shared/code/image_tools.py` and `journal.md`.

## Skills covered

Each M7 skill, with the exercise step that practises it:

- define functions — EX1 2 (`mean_intensity`), EX2 2 (`count_nuclei`)
- use parameters and return values — EX1 2 (a path in, a mean out), EX2 2 and 4 (the
  threshold as a parameter, a count out)
- write docstrings — EX1 2 and 3, EX2 1 (the docstring of `show_image`), EX2 2, EX3 1 (the
  sections Parameters, Returns, Raises and Examples), EX3 3 (Raises)
- move functions into a .py module — EX2 2 (`count_nuclei` into
  `shared/code/image_tools.py`)
- import an own module — EX2 1 (`sys.path` and the import of `show_image`), EX2 3 (the
  import after an edit needs a kernel restart)
- reuse functions across experiments — EX2 1 and 3: the functions live in the project's
  `shared/code/`, not in this experiment, and any experiment imports them with the same
  cell

EX3 also practises raising and catching an error (`raise ValueError`, `try` … `except`).

Requirements from earlier modules used here: variables and data types (EX1 1), loops
(EX1 3, EX2 2), conditions (EX3 3), import modules (EX2 1), numpy arrays (the images),
pandas tables (EX2 2), debug step by step (EX1 1), prompt an LLM for code (EX1 2, EX2 2,
EX3 1 and 3), commit an experiment entry (EX1 4, EX2 5, EX3 5).
