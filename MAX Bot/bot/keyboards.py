"""Построение inline-клавиатур."""

from __future__ import annotations

from maxapi.types import CallbackButton, LinkButton
from maxapi.utils.inline_keyboard import InlineKeyboardBuilder

from bot.content import MENU_ITEMS, URLS


def _back_button(target: str = "menu") -> CallbackButton:
    return CallbackButton(text="◀️ Назад", payload=f"cb:{target}")


def welcome_keyboard() -> list:
    builder = InlineKeyboardBuilder()
    builder.row(
        CallbackButton(text="Политика конфиденциальности", payload="cb:privacy"),
    )
    builder.row(CallbackButton(text="Начать", payload="cb:menu"))
    return [builder.as_markup()]


def main_menu_keyboard() -> list:
    builder = InlineKeyboardBuilder()
    for key, label in MENU_ITEMS:
        builder.row(CallbackButton(text=label, payload=f"cb:{key}"))
    return [builder.as_markup()]


def back_to_menu_keyboard() -> list:
    builder = InlineKeyboardBuilder()
    builder.row(_back_button("menu"))
    return [builder.as_markup()]


def info_services_keyboard() -> list:
    builder = InlineKeyboardBuilder()
    builder.row(LinkButton(text="Минсоцполитики КО", url=URLS["social"]))
    builder.row(LinkButton(text="ОГКУ «ЦСПН»", url=URLS["posobie"]))
    builder.row(LinkButton(text="ГБУ «Центр занятости»", url=URLS["trud"]))
    builder.row(_back_button("menu"))
    return [builder.as_markup()]


def e_services_keyboard() -> list:
    builder = InlineKeyboardBuilder()
    builder.row(LinkButton(text="Список услуг в электронном виде", url=URLS["e_services"]))
    builder.row(_back_button("menu"))
    return [builder.as_markup()]


def appeal_keyboard() -> list:
    builder = InlineKeyboardBuilder()
    builder.row(LinkButton(text="Электронная приемная", url=URLS["internet_reception"]))
    builder.row(LinkButton(text="Платформа обратной связи (ПОС)", url=URLS["pos"]))
    builder.row(LinkButton(text="ВКонтакте", url=URLS["vk"]))
    builder.row(LinkButton(text="Одноклассники", url=URLS["ok"]))
    builder.row(_back_button("menu"))
    return [builder.as_markup()]


def quality_keyboard() -> list:
    builder = InlineKeyboardBuilder()
    builder.row(
        LinkButton(text="Оценить качество услуг", url=URLS["quality_services"]),
    )
    builder.row(
        LinkButton(
            text="Оценить качество мер соц. поддержки",
            url=URLS["quality_measures"],
        ),
    )
    builder.row(
        LinkButton(
            text="Оценить качество рассмотрения обращений",
            url=URLS["quality_appeals"],
        ),
    )
    builder.row(
        LinkButton(
            text="Оценить качество и доступность информации",
            url=URLS["quality_info"],
        ),
    )
    builder.row(_back_button("menu"))
    return [builder.as_markup()]


def survey_keyboard() -> list:
    builder = InlineKeyboardBuilder()
    builder.row(
        LinkButton(
            text="Анкета доступности для МГН",
            url=URLS["survey_accessibility"],
        ),
    )
    builder.row(
        LinkButton(
            text="Опрос по реабилитационным мерам",
            url=URLS["survey_rehab"],
        ),
    )
    builder.row(_back_button("menu"))
    return [builder.as_markup()]


def municipality_list_keyboard(prefix: str, items: list[dict], back_target: str) -> list:
    builder = InlineKeyboardBuilder()
    for item in items:
        builder.row(
            CallbackButton(
                text=item["name"],
                payload=f"cb:{prefix}:{item['id']}",
            )
        )
    builder.row(_back_button(back_target))
    return [builder.as_markup()]


def office_detail_keyboard(back_prefix: str) -> list:
    builder = InlineKeyboardBuilder()
    builder.row(_back_button(back_prefix))
    return [builder.as_markup()]
