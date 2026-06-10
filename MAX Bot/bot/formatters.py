"""Форматирование карточек учреждений."""

from __future__ import annotations


def format_office(office: dict) -> str:
    lines = [f"<b>{office['title']}</b>"]

    address = office.get("address", "–")
    if address and address != "–":
        lines.append(f"\n<b>Адрес:</b> {address}")
    else:
        lines.append("\n<b>Адрес:</b> –")

    lines.append(f"\n<b>Контакты:</b> {office.get('phone', '–')}")

    hours = office.get("hours", "–")
    lines.append(f"\n<b>Время работы:</b> {hours if hours and hours != '–' else '–'}")

    if office.get("reception"):
        lines.append(f"\n<b>Приём граждан:</b> {office['reception']}")

    if office.get("website"):
        lines.append(f"\n<b>Официальный сайт:</b> {office['website']}")

    if office.get("email"):
        lines.append(f"\n<b>Электронная почта:</b> {office['email']}")

    return "".join(lines)


def format_family_offices(offices: list[dict]) -> str:
    if not offices:
        return (
            "По выбранному муниципальному образованию отдельное отделение "
            "не указано. Обратитесь в главный офис:\n\n"
            + format_office({
                "title": "ГБУСО КО «Центр Социальной помощи семье и детям»",
                "address": "г. Калининград, ул. Коммунальная, д. 6",
                "phone": "+7 (4012) 957303",
                "hours": "Пн — Пт: с 9:00 до 18:00 (перерыв 13:00 – 14:00)",
                "website": "https://kcspsd39.ru/",
                "email": "kcspsd@mail.ru",
            })
        )

    parts = []
    for i, office in enumerate(offices):
        if i > 0:
            parts.append("\n\n" + "—" * 20 + "\n\n")
        parts.append(format_office(office))
    return "".join(parts)
