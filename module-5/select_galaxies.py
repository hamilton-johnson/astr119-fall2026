import numpy as np
import pandas as pd



def selection(red_box, blue_box, data):
    """
    The function will make a selection of galaxies,  in the red
    sequence and in the blue cloud based on the box, or
    cutoff parameters, and output a dataframe with sufficient information
    Parameters
    ----------
    red_box is a list of four values [color_min, color_max, logm_min, logm_max] color is N - r in mag, mass is log10 of solar masses"
    blue_box is the same as red_box but for the blue cloud
    the data, filtered as "good" from the notebook
    Return
    ------
    a data frame with mangaid, plateifu, mass, N, r, i, and a column saying "red" or "blue"
    """
    return

if __name__ == "__main__":
    """
    fill this out as well, so that it can be imported or run from cmd line
    and filter the data to "good" like the notebook
    """