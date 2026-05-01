import pandas as pd

from geography_of_brilliance.cleaning import clean_nobel_data


def test_clean_nobel_data_filters_and_normalizes() -> None:
    raw = pd.DataFrame(
        [
            {
                "year": "2001",
                "category": "Physics",
                "laureate_type": "Individual",
                "birth_country": "USA",
            },
            {
                "year": "2002",
                "category": "Chemistry",
                "laureate_type": "Organization",
                "birth_country": "India",
            },
            {
                "year": "1999",
                "category": "Medicine",
                "laureate_type": "Individual",
                "birth_country": "NA",
            },
        ]
    )

    cleaned = clean_nobel_data(raw)

    assert len(cleaned) == 2
    assert cleaned["year"].dtype.kind == "i"
    assert cleaned["decade"].tolist() == [2000, 1990]
    assert cleaned.iloc[0]["birth_country"] == "United States of America"
    assert pd.isna(cleaned.iloc[1]["birth_country"])
