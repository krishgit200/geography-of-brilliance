import pandas as pd

from geography_of_brilliance.analysis import compute_country_metrics, compute_hhi_by_decade


def test_compute_hhi_by_decade() -> None:
    df = pd.DataFrame(
        [
            {"category": "Physics", "birth_country": "A", "decade": 1990},
            {"category": "Chemistry", "birth_country": "A", "decade": 1990},
            {"category": "Medicine", "birth_country": "B", "decade": 1990},
            {"category": "Economics", "birth_country": "B", "decade": 1990},
            {"category": "Physics", "birth_country": "A", "decade": 2000},
            {"category": "Chemistry", "birth_country": "B", "decade": 2000},
            {"category": "Medicine", "birth_country": "C", "decade": 2000},
            {"category": "Economics", "birth_country": "D", "decade": 2000},
        ]
    )

    result = compute_hhi_by_decade(df, min_laureates=4).sort_values("decade")

    assert result["decade"].tolist() == [1990, 2000]
    assert result["hhi"].round(3).tolist() == [0.5, 0.25]


def test_compute_country_metrics() -> None:
    df_ind = pd.DataFrame({"birth_country": ["A", "A", "B", "C"]})
    countries = pd.DataFrame(
        {
            "country": ["A", "B", "C"],
            "population_millions": [200, 100, 50],
            "gdp_billion_usd": [1000, 500, 250],
        }
    )

    filtered, merged = compute_country_metrics(df_ind, countries, min_prizes=1)
    row_a = merged[merged["country"] == "A"].iloc[0]

    assert len(filtered) == 3
    assert row_a["nobel_count"] == 2
    assert row_a["prizes_per_100m"] == 1
    assert row_a["prizes_per_trillion_gdp"] == 2
