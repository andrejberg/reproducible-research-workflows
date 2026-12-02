# M7 – How do I write reusable functions?

You count the cell nuclei in fluorescence microscopy images of sparse and dense fields.
You turn repeated code into functions with parameters, return values and docstrings, and
move them into the project's `shared/code/` folder.

You leave with documented functions in one place, which every experiment in your project
can import instead of copying code.

## Before you start

1. In `experiments/2026-11-11_nuclei-counts/`, open `code/count_nuclei.ipynb`. The
   exercises are in its markdown cells, and below.
2. Open [GWDG Chat AI](https://chat-ai.academiccloud.de) in a second browser tab, or
   another chat service you use. You copy code from the notebook into the chat, and the
   answer back into a notebook cell or into `shared/code/image_tools.py`.

A function gives a piece of code a name, parameters for what changes between uses, and a
return value. You write it once and call it wherever you need it, so a fix in one place
fixes every use.

When you work with the LLM:

- Put only public or made-up data into an LLM. The images are published under CC0, and
  you paste only code.
- Say what you have and what you want: paste the cells that define the names you use, such
  as `sparse_images` and `TABLES`, and say that you work in a Jupyter notebook. The chat
  runs no code, so it knows only what you paste.
- The LLM gives different code each time, and other services give different code again.
  Judge it by its result, which you check yourself.

## EX1: Write a function (15 min, on your own)

The three cells below measure the mean intensity of three sparse fields, with the same
code copied three times. Turn it into one function, so that a fix or a change happens in
one place only.

1. Run the code cells above and the three cells below one by one (Shift + Enter) and read
   their comments. You should see `4 sparse images, 4 dense images` and three mean
   intensities, each with its image, but the second and the third are the same, 0.188.
   Compare the three cells and find the copy-paste slip that causes it.
2. Copy the cells `# Paths …` and `# Mean intensity of image 1` into the chat and ask for
   a function, for example:

   > Turn this code into a function `mean_intensity(path)` that loads the image at
   > `path`, scales it to 0–1 and returns its mean intensity instead of printing it.
   > Give it a docstring that says what the function does, what its parameter is and
   > what it returns.

   Run it in the cell `# your task: the function mean_intensity`. Nothing is printed:
   running a definition only creates the function.
3. In the cell `# your task: use mean_intensity`, write a loop that prints the name of each
   file in `sparse_images` with its `mean_intensity`, and add `help(mean_intensity)`
   below it. You should see four values, the third one 0.145, not 0.188, and your
   docstring.
4. Save the notebook (Ctrl + S) and open the Git panel. It should list `count_nuclei.ipynb`
   as changed. Stage it, write a short message, for example
   `write the function mean_intensity`, and commit.

## EX2: Move a function into a module (20 min, in groups of up to four)

A function in a notebook serves only that notebook. In the project's
`shared/code/image_tools.py`, a Python file of functions (a module), every experiment can
import it. The file already has one function, `show_image`. Add yours next to it and
count the nuclei in both image sets.

1. Run the three cells below one by one and read their comments. The first makes
   `shared/code/` importable and imports `show_image` from `image_tools.py`, the second
   prints its docstring, and the third counts the nuclei of one dense field with a
   threshold and shows the field and its objects with `show_image`. You should see
   `120 objects above the threshold 0.25` and two images.
2. Copy the cells `# The images of each set` and `# Count the nuclei in one field` into
   the chat and ask, for example:

   > Write a function `count_nuclei(image, threshold)` with a docstring. `image` is a
   > fluorescence image as a numpy array scaled to 0–1. The function labels the
   > connected objects above `threshold` with `scipy.ndimage.label` and returns their
   > number. Then write a loop that loads each image in `sparse_images` and
   > `dense_images` as in my code, counts its nuclei with `count_nuclei(image,
   > threshold=0.25)` and collects a pandas table `counts` with the columns
   > `image_set`, `file` and `nuclei`. Print the mean of `nuclei` per `image_set` and
   > write `counts` to `TABLES / "nuclei-counts.csv"`. Create `TABLES` if it is missing.

   Open `shared/code/image_tools.py` in the file browser (in `work/rrw-workshop/`),
   paste the function with its import line at the end, and save the file (Ctrl + S).
   Paste the loop into the cell `# your task: count the nuclei in both sets`.
3. In the first cell below, change the import to
   `from image_tools import show_image, count_nuclei`. Then restart the kernel and run all
   cells (Run → Restart Kernel and Run All Cells): Python reads a module once, at its
   first import, so the notebook sees your edit only after a restart. You should see a
   mean of about 52 nuclei for the sparse and about 142 for the dense fields.
4. In your group, look at the two images from step 1: do nuclei that touch count as one
   object? Then try the thresholds 0.2 and 0.35 in the loop. Which threshold do you agree
   on, and why is it a parameter rather than a number fixed inside the function?
5. Save the notebook and open the Git panel. It should list `count_nuclei.ipynb` and
   `shared/code/image_tools.py` as changed and `nuclei-counts.csv` as untracked. Stage
   them all, write a short message, for example `count nuclei with a shared function`,
   and commit.

## EX3: Document a function and handle a wrong input (30 min, homework)

Whoever uses `count_nuclei` from `shared/code/` reads its docstring, not its code. A
complete docstring says what goes in, what comes out and which errors to expect, and a
clear error is better than a wrong count that nobody notices.

1. In the cell `# your task: the docstring of count_nuclei`, run `help(count_nuclei)`
   and compare it with the docstring of `show_image` in `shared/code/image_tools.py`,
   which has the sections Parameters, Returns, Raises and Examples. Copy both functions
   into the chat and ask, for example:

   > Rewrite the docstring of `count_nuclei` in the NumPy docstring style, with the
   > sections Parameters, Returns, Raises and Examples, like the docstring of
   > `show_image`.

   Paste the new docstring over the old one in `image_tools.py` and save the file.
2. In the cell `# your task: a threshold that does not fit`, run:

   ```python
   try:
       print(count_nuclei(image, threshold=25))
   except ValueError as error:
       print(f"Not counted: {error}")
   ```
   <br>

   You should see `0`: a threshold of 25 on an image scaled to 0–1 keeps no pixel, and
   nothing tells you that the count is wrong.
3. Ask the LLM to make `count_nuclei` stop with an error instead, for example:

   > Add a check to `count_nuclei`: if `threshold` is not between 0 and 1, raise a
   > `ValueError` with a message that says which values are allowed and which value was
   > given. Add the error to the section Raises of the docstring.

   Paste the new function over the old one in `image_tools.py`, save the file, and
   restart the kernel and run all cells. The cell from step 2 now prints `Not counted:`
   and your message: `raise` stops the function with an error, and `try` … `except
   ValueError` catches it, so the notebook runs on.
4. Add an entry for today at the top of `journal.md` (in `work/rrw-workshop/`): which
   functions are in `shared/code/image_tools.py`, and which threshold your counts use.
5. Save the notebook and open the Git panel. It should list `count_nuclei.ipynb`,
   `shared/code/image_tools.py` and `journal.md` as changed. Stage them all, write a short
   message, for example `document count_nuclei and check its threshold`, and commit.

## Solutions

A reference solution for all three exercises is in `~/modules/m7/solutions/`. Its
`README.md` gives the results that do not depend on the LLM and the answers step by step;
`experiment/` shows the completed experiment files, `shared/` the completed
`image_tools.py`, and `journal-entry.md` a journal entry. Try the exercise first, then
compare.

## Data credit

The images are a subset of image set BBBC039v1 (Caicedo et al. 2018), "Nuclei of U2OS
cells in a chemical screen", available from the Broad Bioimage Benchmark Collection
(Ljosa et al., Nature Methods, 2012): <https://bbbc.broadinstitute.org/BBBC039>, released
under [CC0](https://creativecommons.org/publicdomain/zero/1.0/). See the experiment's
README.
