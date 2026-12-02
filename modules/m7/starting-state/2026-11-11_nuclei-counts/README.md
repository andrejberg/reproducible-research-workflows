# Nuclei counts in sparse and dense fields

This experiment counts the cell nuclei in fluorescence microscopy images with a simple
threshold, and compares the counts in two sets of fields: sparse and dense.

Structured metadata, input and output paths and the software environment are recorded in
[`metadata.yml`](metadata.yml).

## Purpose

How many nuclei does each field hold, and how well does a simple threshold count them in
sparse and in dense fields?

## Method

1. U2OS cells were stained with Hoechst, a DNA stain, and imaged with a fluorescence
   microscope, one field of view per compound in a chemical screen (see Data credit).
2. `code/count_nuclei.ipynb` reads each image as a numpy array and scales it to 0–1 by
   its brightest pixel.
3. The same notebook keeps the pixels above a threshold and counts the connected objects
   with `scipy.ndimage.label`, one count per image. The functions it uses are in the
   project's `shared/code/image_tools.py`.

## Files and names

- `data/raw/` holds the data as it came from its source. Nothing in it is ever changed.
  - `sparse/`: four fields with about 50–60 nuclei each.
  - `dense/`: four fields with about 120–160 nuclei each.
  - Each file is a 16-bit TIFF image of 520 × 696 pixels with its name from the source,
    for example `IXMtest_A24_s9_w1….tif`: plate `IXMtest`, well `A24`, site `s9`.
- `results/tables/` holds tables the code computes.
- File names are lowercase, with words joined by hyphens and no spaces, for example
  `nuclei-counts.csv`. The raw images keep their names from the source.

## Data generated or processed

- <processed data file and its meaning>

## Observations and interpretation

- What was expected?
- What was observed?
- What errors, warnings or unexpected results occurred?

## Reproducing this experiment

1. Open the experiment folder in JupyterLab.
2. Check that the project's `shared/code/image_tools.py` is there.
3. Run `code/count_nuclei.ipynb` from top to bottom (Run → Run All Cells).

## Limitations and next steps

- The two sets are sorted by how many nuclei a field holds, not by a treatment: each field
  comes from a different compound. The comparison is about counting, not about biology.
- A threshold joins nuclei that touch into one object.

## Data credit

The images are a subset of image set BBBC039v1 (Caicedo et al. 2018), "Nuclei of U2OS
cells in a chemical screen", available from the Broad Bioimage Benchmark Collection
(Ljosa et al., Nature Methods, 2012): <https://bbbc.broadinstitute.org/BBBC039>. The image
set is released under [CC0](https://creativecommons.org/publicdomain/zero/1.0/): its
contributors waived all copyright and related rights.
