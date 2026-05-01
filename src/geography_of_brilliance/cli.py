import argparse
import logging
from pathlib import Path

from .pipeline import run_analysis

logger = logging.getLogger(__name__)


def parse_args() -> argparse.Namespace:
    project_root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description="Run Nobel geography analysis pipeline.")
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=project_root / "data",
        help="Directory containing input CSV files.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=project_root / "outputs",
        help="Directory for generated charts.",
    )
    parser.add_argument(
        "--show",
        action="store_true",
        help="Display chart windows while running.",
    )
    parser.add_argument(
        "--log-level",
        default="INFO",
        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
        help="Logging verbosity.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    logging.basicConfig(
        level=getattr(logging, args.log_level),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
    result = run_analysis(data_dir=args.data_dir, output_dir=args.output_dir, show=args.show)
    logger.info("Individual laureates: %s", result["individual_laureates"])
    logger.info("Unique countries: %s", result["unique_countries"])
    logger.info("Countries in analysis: %s", result["countries_in_analysis"])
    logger.info("Charts written to: %s", result["output_dir"])


if __name__ == "__main__":
    main()
