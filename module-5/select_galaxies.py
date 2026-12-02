import numpy as np
import pandas as pd



def selection(red_box, blue_box, data):
    """
    The function will make a selection of galaxies,  in the red
    sequence and in the blue cloud based on the box, or
    cutoff parameters, and output a dataframe with sufficient information
    Parameters
    ----------
    red_box is a list of four values [color_min, color_max, logm_min, logm_max] color is N - r in mag, mass is log10 of solar masses
    blue_box is the same as red_box but for the blue cloud
    the data, filtered as "good" from the notebook
    Return
    ------
    a data frame with mangaid, plateifu, mass, N, r, i, and a column saying "red" or "blue"
    """
    # same color and mass as Step 9 of the notebook
    color = data["nsa_elpetro_absmag_N"] - data["nsa_elpetro_absmag_r"]
    logmass = np.log10(data["nsa_elpetro_mass"])

    # unpack each box into its four limits, then build a True/False mask
    r_cmin, r_cmax, r_mmin, r_mmax = red_box
    b_cmin, b_cmax, b_mmin, b_mmax = blue_box
    red_mask = (color > r_cmin) & (color < r_cmax) & (logmass > r_mmin) & (logmass < r_mmax)
    blue_mask = (color > b_cmin) & (color < b_cmax) & (logmass > b_mmin) & (logmass < b_mmax)

    columns = ["mangaid", "plateifu", "nsa_elpetro_mass",
               "nsa_elpetro_absmag_N", "nsa_elpetro_absmag_r", "nsa_elpetro_absmag_i"]
    red = data.loc[red_mask, columns].copy()
    red["group"] = "red"
    blue = data.loc[blue_mask, columns].copy()
    blue["group"] = "blue"

    result = pd.concat([red, blue])  # red rows first, then blue
    for col in ["mangaid", "plateifu"]:
        result[col] = result[col].str.strip("b'").str.strip("'")
    return result

if __name__ == "__main__":
    """
    fill this out as well, so that it can be imported or run from cmd line
    and filter the data to "good" like the notebook
    """