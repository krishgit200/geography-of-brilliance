import logging
from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns

from .analysis import compute_country_metrics, compute_hhi_by_decade, reshape_rd_spending
from .cleaning import clean_nobel_data
from .io import load_datasets
from .visualization import (
    plot_hhi,
    plot_india_reality,
    plot_key_findings,
    plot_normalized_rankings,
    plot_rd_trajectory,
)

logger = logging.getLogger(__name__)


def run_analysis(data_dir: Path, output_dir: Path, show: bool = False) -> dict:
    sns.set_theme(style="darkgrid", context="talk")
    logger.info("Loading datasets from %s", Path(data_dir).resolve())

    nobel, countries, rd_spending = load_datasets(data_dir)
    logger.info(
        "Loaded datasets: nobel=%s rows, countries=%s rows, rd_spending=%s rows",
        len(nobel),
        len(countries),
        len(rd_spending),
    )
    cleaned = clean_nobel_data(nobel)
    hhi_df = compute_hhi_by_decade(cleaned)
    merged_filtered, _ = compute_country_metrics(cleaned, countries)
    rd_long = reshape_rd_spending(rd_spending)

    charts = [
        ("output1_hhi.png", plot_hhi(hhi_df)),
        ("output2_normalized_rankings.png", plot_normalized_rankings(merged_filtered)),
        ("output3_rd_trajectory.png", plot_rd_trajectory(rd_long)),
        ("output4_india_reality.png", plot_india_reality(merged_filtered)),
        ("output5_key_findings.png", plot_key_findings()),
    ]

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    for filename, fig in charts:
        target_file = output_path / filename
        fig.savefig(target_file, dpi=300, bbox_inches="tight")
        logger.info("Saved chart: %s", target_file)
        if show:
            fig.show()
        plt.close(fig)

    summary = {
        "individual_laureates": int(cleaned.shape[0]),
        "unique_countries": int(cleaned["birth_country"].nunique()),
        "countries_in_analysis": int(len(merged_filtered)),
        "output_dir": str(output_path.resolve()),
    }
    logger.info("Analysis complete: %s", summary)
    return summary
