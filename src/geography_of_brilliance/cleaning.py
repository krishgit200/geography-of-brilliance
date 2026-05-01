import numpy as np
import pandas as pd

from .constants import COUNTRY_FIXES


def clean_nobel_data(raw_nobel: pd.DataFrame) -> pd.DataFrame:
    df_ind = raw_nobel[raw_nobel["laureate_type"] == "Individual"].copy()
    df_ind["year"] = df_ind["year"].astype(int)
    df_ind["decade"] = (df_ind["year"] // 10) * 10
    df_ind["birth_country"] = df_ind["birth_country"].replace("NA", np.nan)
    df_ind["birth_country"] = df_ind["birth_country"].replace(COUNTRY_FIXES)
    return df_ind
