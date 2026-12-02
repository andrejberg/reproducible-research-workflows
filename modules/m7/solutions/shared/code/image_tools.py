"""Functions for fluorescence microscopy images, used by more than one experiment.

Import them in a notebook in experiments/<experiment>/code/ with:

    import sys
    sys.path.append("../../../shared/code")
    from image_tools import show_image
"""

import matplotlib.pyplot as plt


def show_image(image, title=""):
    """Show a two-dimensional image in grey, with a colour bar.

    Parameters
    ----------
    image : numpy.ndarray
        The image as a two-dimensional array, for example a fluorescence image scaled
        to 0–1, or a mask of True and False values.
    title : str, optional
        The text above the image. Empty by default.

    Returns
    -------
    None
        The function only draws the image.

    Raises
    ------
    TypeError
        If ``image`` is not two-dimensional, raised by matplotlib.

    Examples
    --------
    >>> show_image(image, "first sparse field")
    """
    figure, axes = plt.subplots(figsize=(6, 4.5))
    shown = axes.imshow(image, cmap="gray")
    figure.colorbar(shown, ax=axes)
    axes.set_title(title)
    axes.set_axis_off()
    plt.show()


from scipy import ndimage


def count_nuclei(image, threshold):
    """Count the nuclei in a fluorescence image with a threshold.

    Parameters
    ----------
    image : numpy.ndarray
        The image as a two-dimensional array, scaled to 0–1.
    threshold : float
        Pixels brighter than this value belong to a nucleus. Between 0 and 1.

    Returns
    -------
    int
        The number of connected objects above the threshold. Nuclei that touch count
        as one object.

    Raises
    ------
    ValueError
        If ``threshold`` is not between 0 and 1.

    Examples
    --------
    >>> count_nuclei(image, threshold=0.25)
    120
    """
    if not 0 <= threshold <= 1:
        raise ValueError(f"threshold must be between 0 and 1 for an image scaled to 0–1, "
                         f"but it is {threshold}")
    objects, count = ndimage.label(image > threshold)
    return count
