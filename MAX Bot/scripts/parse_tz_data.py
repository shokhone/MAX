"""Генерация data/*.json из tz_content.txt (однократный запуск)."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TZ_FILE = ROOT / "tz_content.txt"
DATA_DIR = ROOT / "bot" / "data"


def parse_office_block(lines: list[str]) -> dict:
    office: dict[str, str] = {"title": lines[0].strip()}
    for line in lines[1:]:
        if line.startswith("Адрес:"):
            office["address"] = line.removeprefix("Адрес:").strip()
        elif line.startswith("Контакты:"):
            office["phone"] = line.removeprefix("Контакты:").strip()
        elif line.startswith("Время работы:"):
            office["hours"] = line.removeprefix("Время работы:").strip()
        elif line.startswith("Прием граждан:"):
            office["reception"] = line.removeprefix("Прием граждан:").strip()
        elif line.startswith("Официальный сайт:"):
            office["website"] = line.removeprefix("Официальный сайт:").strip()
        elif line.startswith("Электронная почта:"):
            office["email"] = line.removeprefix("Электронная почта:").strip()
    return office


def slugify(title: str) -> str:
    mapping = {
        "Город Калининград": "kaliningrad",
        "Багратионовский МО": "bagrationovsk",
        "Балтийской ГО": "baltiysk",
        "Балтийский ГО": "baltiysk",
        "Гвардейский МО": "gvardeysk",
        "Гурьевский МО": "guryevsk",
        "Гусевский ГО": "gusev",
        "Зеленоградский МО": "zelenogradsk",
        "Краснознаменский МО": "krasnoznamensk",
        "Ладушкинский ГО": "ladushkin",
        "Мамоновский ГО": "mamonovo",
        "Неманский МО": "neman",
        "Нестеровский МО": "nesterov",
        "Озерский МО": "ozersk",
        "Пионерский ГО": "pionersk",
        "Полесский МО": "polessk",
        "Правдинский МО": "pravdinsk",
        "Светловский ГО": "svetly",
        "Светлогорский ГО": "svetlogorsk",
        "Славский МО": "slavsk",
        "Советский ГО": "sovetsk",
        "Черняховский МО": "chernyakhovsk",
        "Янтарный ГО": "yantarny",
    }
    return mapping.get(title.strip(), re.sub(r"[^a-z0-9]+", "_", title.lower()))


def extract_section(text: str, start_marker: str, end_marker: str) -> str:
    start = text.index(start_marker)
    end = text.index(end_marker, start)
    return text[start:end]


def parse_cspn(text: str) -> list[dict]:
    section = extract_section(text, "Кнопка 6\n", "Кнопка 7\n")
    lines = section.splitlines()
    municipalities: list[str] = []
    offices: list[dict] = []
    in_muni = False
    in_offices = False
    current_block: list[str] = []

    for line in lines:
        if line == "Выберите муниципальное образование":
            in_muni = True
            continue
        if line.startswith("При нажатии на муниципальное образование"):
            in_muni = False
            in_offices = True
            continue
        if in_muni and line and not line.startswith("При нажатии"):
            municipalities.append(line)
        if in_offices:
            if line.startswith(("Калининградский", "Багратионовский", "Балтийский", "Гвардейский",
                                "Гурьевский", "Гусевский", "Зеленоградский", "Краснознаменский",
                                "Ладушкинский", "Мамоновскиий", "Неманский", "Нестеровский",
                                "Озерский", "Пионерский", "Полесский", "Правдинский",
                                "Светловский", "Светлогорский", "Славский", "Советский",
                                "Черняховский", "Янтарный")):
                if current_block:
                    offices.append(parse_office_block(current_block))
                current_block = [line]
            elif current_block and line and line != "Назад":
                current_block.append(line)
    if current_block:
        offices.append(parse_office_block(current_block))

    result = []
    for i, muni in enumerate(municipalities):
        office = offices[i] if i < len(offices) else {}
        result.append({
            "id": slugify(muni),
            "name": muni,
            **office,
        })
    return result


def parse_employment(text: str) -> list[dict]:
    section = extract_section(text, "Кнопка 7\n", "Кнопка 8\n")
    lines = section.splitlines()
    municipalities: list[str] = []
    offices: list[dict] = []
    in_muni = False
    in_offices = False
    current_block: list[str] = []

    for line in lines:
        if line == "Выберите муниципальное образование":
            in_muni = True
            continue
        if line.startswith("При нажатии на муниципальное образование"):
            in_muni = False
            in_offices = True
            continue
        if in_muni and line and not line.startswith("При нажатии"):
            municipalities.append(line)
        if in_offices:
            if line.startswith("ГБУ Калининградской области"):
                if current_block:
                    offices.append(parse_office_block(current_block))
                current_block = [line.strip()]
            elif current_block and line and line != "Назад":
                current_block.append(line.strip())
    if current_block:
        offices.append(parse_office_block(current_block))

    result = []
    for i, muni in enumerate(municipalities):
        office = offices[i] if i < len(offices) else {}
        result.append({
            "id": slugify(muni),
            "name": muni,
            **office,
        })
    return result


def parse_family(text: str) -> list[dict]:
    section = text.split("Кнопка 8\n", 1)[1]
    lines = section.splitlines()
    municipalities: list[str] = []
    offices: list[dict] = []
    in_muni = False
    in_offices = False
    current_block: list[str] = []

    for line in lines:
        if line == "Выберите муниципальное образование":
            in_muni = True
            continue
        if line.startswith("При нажатии на муниципальное образование"):
            in_muni = False
            in_offices = True
            continue
        if in_muni and line and not line.startswith("При нажатии"):
            municipalities.append(line)
        if in_offices:
            if (line.startswith("ГБУСО КО") or line.startswith("Отделение ")):
                if current_block:
                    offices.append(parse_office_block(current_block))
                current_block = [line.strip()]
            elif current_block and line and line != "Назад":
                current_block.append(line.strip())
    if current_block:
        offices.append(parse_office_block(current_block))

    # Для семейного центра: одно МО может соответствовать нескольким отделениям
    muni_to_offices: dict[str, list[dict]] = {slugify(m): [] for m in municipalities}

    family_mapping = {
        "kaliningrad": ["ГБУСО КО", "Отделение социальной службы", "Отделение профилактики безнадзорности",
                        "Отделение постинтернатного", "Отделение психолого"],
        "baltiysk": ["Отделение социальной помощи семье и детям в МО «Балтийский"],
        "yantarny": ["Отделение социальной помощи семье и детям в МО «Балтийский"],  # shared
        "gvardeysk": ["Отделение социальной помощи семье и детям в МО «Гвардейский"],
        "guryevsk": ["Отделение социальной помощи семье и детям в МО «Гурьевский"],
        "krasnoznamensk": ["Отделение социальной помощи семье и детям в МО «Краснознаменский"],
        "ladushkin": ["Отделение социальной помощи семье и детям в МО «Ладушкинский"],
        "mamonovo": ["Отделение социальной помощи семье и детям в МО «Мамоновский"],
        "neman": ["Отделение социальной помощи семье и детям в МО «Неманский"],
        "nesterov": ["Отделение социальной помощи семье и детям в МО «Нестеровский"],
        "ozersk": ["Отделение социальной помощи семье и детям в МО «Озёрский"],
        "pionersk": ["Отделение социальной помощи семье и детям в МО «Пионерский"],
        "svetlogorsk": ["Отделение социальной помощи семье и детям в МО «Пионерский"],
        "polessk": ["Отделение социальной помощи семье и детям в МО «Полесский"],
        "svetly": ["Отделение социальной помощи семье и детям в МО «Светловский"],
        "slavsk": ["Отделение социальной помощи семье и детям в МО «Славский"],
        "sovetsk": ["Отделение социальной помощи семье и детям в МО «Советский"],
        "chernyakhovsk": ["Отделение социальной помощи семье и детям в МО «Черняховский"],
    }

    for office in offices:
        title = office["title"]
        assigned = False
        for muni_id, prefixes in family_mapping.items():
            if any(title.startswith(p) or p in title for p in prefixes):
                muni_to_offices[muni_id].append(office)
                assigned = True
                break
        if not assigned:
            for muni in municipalities:
                if muni.lower().split()[0] in title.lower():
                    muni_to_offices[slugify(muni)].append(office)
                    break

    result = []
    for muni in municipalities:
        mid = slugify(muni)
        result.append({
            "id": mid,
            "name": muni,
            "offices": muni_to_offices.get(mid, []),
        })
    return result


def main() -> None:
    text = TZ_FILE.read_text(encoding="utf-8")
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    data = {
        "cspn_offices": parse_cspn(text),
        "employment_centers": parse_employment(text),
        "family_centers": parse_family(text),
    }
    for name, items in data.items():
        path = DATA_DIR / f"{name}.json"
        path.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Wrote {path} ({len(items)} items)")


if __name__ == "__main__":
    main()
