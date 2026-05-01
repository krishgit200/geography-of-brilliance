import json
from pathlib import Path
from typing import Any, cast

_CONFIG_DIR = Path(__file__).resolve().parent / "config"


def _load_json_config(filename: str) -> Any:
    with (_CONFIG_DIR / filename).open("r", encoding="utf-8") as file:
        return json.load(file)


SCIENCE_CATEGORIES = cast(list[str], _load_json_config("science_categories.json"))
COUNTRY_FIXES = cast(dict[str, str], _load_json_config("country_fixes.json"))
INDIA_PEERS = cast(list[str], _load_json_config("india_peers.json"))
RD_ORDER = cast(list[str], _load_json_config("rd_order.json"))
RD_PALETTE = cast(dict[str, str], _load_json_config("rd_palette.json"))
KEY_FINDINGS = cast(list[dict[str, str]], _load_json_config("key_findings.json"))
