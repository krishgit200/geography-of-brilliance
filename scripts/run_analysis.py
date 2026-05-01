try:
    from geography_of_brilliance.cli import main
except ModuleNotFoundError as exc:
    raise SystemExit(
        "Package not installed. Run: pip install -e .  (or pip install -e .[dev])"
    ) from exc


if __name__ == "__main__":
    main()
