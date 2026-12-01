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
