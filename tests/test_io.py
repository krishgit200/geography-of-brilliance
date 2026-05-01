from pathlib import Path

import pandas as pd
import pytest

from geography_of_brilliance.io import load_datasets


def _write_valid_datasets(base: Path) -> None:
    pd.DataFrame(
        [
            {
                "year": "2001",
                "category": "Physics",
                "laureate_type": "Individual",
                "birth_country": "USA",
            }
        ]
    ).to_csv(base / "noble.csv", index=False)
    pd.DataFrame(
        [
            {
                "country": "India",
                "population_millions": "1400",
                "gdp_billion_usd": "3500",
            }
        ]
    ).to_csv(base / "countries_gdp_population.csv", index=False)
    pd.DataFrame(
        [
            {
                "year": "1996",
                "India": "0.65",
                "China": "0.57",
                "United States of America": "2.44",
                "Germany": "2.19",
                "South Korea": "2.21",
                "Japan": "2.77",
                "United Kingdom": "1.84",
            }
        ]
    ).to_csv(base / "india_rd_spending.csv", index=False)


def test_load_datasets_validates_and_coerces(tmp_path: Path) -> None:
    _write_valid_datasets(tmp_path)

    nobel, countries, rd = load_datasets(tmp_path)

    assert nobel["year"].dtype.kind in {"i", "u", "f"}
    assert countries["population_millions"].dtype.kind in {"i", "u", "f"}
    assert rd["India"].dtype.kind in {"i", "u", "f"}


def test_load_datasets_missing_columns(tmp_path: Path) -> None:
    _write_valid_datasets(tmp_path)
    pd.DataFrame([{"country": "India", "population_millions": "1400"}]).to_csv(
        tmp_path / "countries_gdp_population.csv",
        index=False,
    )

    with pytest.raises(ValueError, match="missing required columns"):
        load_datasets(tmp_path)


def test_load_datasets_non_numeric(tmp_path: Path) -> None:
    _write_valid_datasets(tmp_path)
    pd.DataFrame(
        [
            {
                "year": "1996",
                "India": "0.65",
                "China": "bad",
                "United States of America": "2.44",
                "Germany": "2.19",
                "South Korea": "2.21",
                "Japan": "2.77",
                "United Kingdom": "1.84",
            }
        ]
    ).to_csv(tmp_path / "india_rd_spending.csv", index=False)

    with pytest.raises(ValueError, match="non-numeric value"):
        load_datasets(tmp_path)
