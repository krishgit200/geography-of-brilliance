from pathlib import Path

import pandas as pd

NOBEL_REQUIRED_COLUMNS = {
    "year",
    "category",
    "laureate_type",
    "birth_country",
}
COUNTRIES_REQUIRED_COLUMNS = {
    "country",
    "population_millions",
    "gdp_billion_usd",
}
RD_REQUIRED_COLUMNS = {
    "year",
    "India",
    "China",
    "United States of America",
    "Germany",
    "South Korea",
    "Japan",
    "United Kingdom",
}
RD_NUMERIC_COLUMNS = [
    "year",
    "India",
    "China",
    "United States of America",
    "Germany",
    "South Korea",
    "Japan",
    "United Kingdom",
]


def _assert_required_columns(df: pd.DataFrame, dataset_name: str, required: set[str]) -> None:
    missing = sorted(required.difference(df.columns))
    if missing:
        raise ValueError(f"{dataset_name} is missing required columns: {', '.join(missing)}")


def _coerce_numeric(df: pd.DataFrame, dataset_name: str, columns: list[str]) -> pd.DataFrame:
    cleaned = df.copy()
    for column in columns:
        coerced = pd.to_numeric(cleaned[column], errors="coerce")
        if coerced.isna().any():
            invalid_count = int(coerced.isna().sum())
            raise ValueError(
                f"{dataset_name}.{column} contains {invalid_count} non-numeric value(s)."
            )
        cleaned[column] = coerced
    return cleaned


def load_datasets(data_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    base = Path(data_dir)
    nobel_path = base / "noble.csv"
    countries_path = base / "countries_gdp_population.csv"
    rd_spending_path = base / "india_rd_spending.csv"

    for file_path in (nobel_path, countries_path, rd_spending_path):
        if not file_path.exists():
            raise FileNotFoundError(f"Required dataset not found: {file_path}")

    nobel = pd.read_csv(nobel_path)
    countries = pd.read_csv(countries_path)
    rd_spending = pd.read_csv(rd_spending_path)

    _assert_required_columns(nobel, "noble.csv", NOBEL_REQUIRED_COLUMNS)
    _assert_required_columns(
        countries, "countries_gdp_population.csv", COUNTRIES_REQUIRED_COLUMNS
    )
    _assert_required_columns(rd_spending, "india_rd_spending.csv", RD_REQUIRED_COLUMNS)

    nobel = _coerce_numeric(nobel, "noble.csv", ["year"])
    countries = _coerce_numeric(
        countries,
        "countries_gdp_population.csv",
        ["population_millions", "gdp_billion_usd"],
    )
    rd_spending = _coerce_numeric(rd_spending, "india_rd_spending.csv", RD_NUMERIC_COLUMNS)

    return nobel, countries, rd_spending
