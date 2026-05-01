import pandas as pd

from .constants import SCIENCE_CATEGORIES


def compute_hhi(series: pd.Series) -> float:
    counts = series.value_counts(normalize=True)
    return float((counts**2).sum())


def compute_hhi_by_decade(df_ind: pd.DataFrame, min_laureates: int = 10) -> pd.DataFrame:
    science = df_ind[
        df_ind["category"].isin(SCIENCE_CATEGORIES) & df_ind["birth_country"].notna()
    ].copy()

    rows: list[dict] = []
    for decade in sorted(science["decade"].unique()):
        subset = science[science["decade"] == decade]["birth_country"]
        if len(subset) >= min_laureates:
            rows.append(
                {
                    "decade": decade,
                    "hhi": compute_hhi(subset),
                    "n_laureates": len(subset),
                    "n_countries": subset.nunique(),
                }
            )

    return pd.DataFrame(rows)


def compute_country_metrics(
    df_ind: pd.DataFrame, countries: pd.DataFrame, min_prizes: int = 3
) -> tuple[pd.DataFrame, pd.DataFrame]:
    country_counts = df_ind["birth_country"].value_counts().reset_index()
    country_counts.columns = ["country", "nobel_count"]

    merged = country_counts.merge(countries, on="country", how="inner")
    merged["prizes_per_100m"] = merged["nobel_count"] / (merged["population_millions"] / 100)
    merged["prizes_per_trillion_gdp"] = merged["nobel_count"] / (
        merged["gdp_billion_usd"] / 1000
    )
    merged_filtered = merged[merged["nobel_count"] >= min_prizes].copy()
    return merged_filtered, merged


def reshape_rd_spending(rd_spending: pd.DataFrame) -> pd.DataFrame:
    countries = [c for c in rd_spending.columns if c != "year"]
    return pd.melt(
        rd_spending,
        id_vars=["year"],
        value_vars=countries,
        var_name="country",
        value_name="rd_pct_gdp",
    )
