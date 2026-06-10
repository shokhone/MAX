"""Загрузка справочных данных."""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

DATA_DIR = Path(__file__).parent


@lru_cache
def _load(name: str) -> list[dict]:
    path = DATA_DIR / f"{name}.json"
    return json.loads(path.read_text(encoding="utf-8"))


def get_cspn_offices() -> list[dict]:
    return _load("cspn_offices")


def get_employment_centers() -> list[dict]:
    return _load("employment_centers")


def get_family_centers() -> list[dict]:
    return _load("family_centers")


def find_by_id(items: list[dict], item_id: str) -> dict | None:
    for item in items:
        if item["id"] == item_id:
            return item
    return None
