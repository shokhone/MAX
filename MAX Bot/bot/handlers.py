"""Обработчики событий бота."""

from __future__ import annotations

import logging
from pathlib import Path

from maxapi import Bot, Dispatcher
from maxapi.types import BotStarted, CommandStart, MessageCallback, MessageCreated
from maxapi.types.input_media import InputMedia

from bot.content import (
    APPEAL_TEXT,
    INFO_SERVICES_TEXT,
    QUALITY_TEXT,
    SURVEY_TEXT,
    WELCOME_TEXT,
)
from bot.data import (
    find_by_id,
    get_cspn_offices,
    get_employment_centers,
    get_family_centers,
)
from bot.formatters import format_family_offices, format_office
from bot.keyboards import (
    appeal_keyboard,
    e_services_keyboard,
    info_services_keyboard,
    main_menu_keyboard,
    municipality_list_keyboard,
    office_detail_keyboard,
    quality_keyboard,
    survey_keyboard,
    welcome_keyboard,
)

logger = logging.getLogger(__name__)

PRIVACY_POLICY_PATH = Path(__file__).resolve().parents[1] / "assets" / "privacy_policy.pdf"

# chat_id -> message_id отправленного PDF политики конфиденциальности
_privacy_messages: dict[int, str] = {}

dp = Dispatcher()


async def _remove_privacy_message(bot: Bot, chat_id: int) -> None:
    message_id = _privacy_messages.pop(chat_id, None)
    if not message_id:
        return
    try:
        await bot.delete_message(message_id)
    except Exception:
        logger.exception("Не удалось удалить сообщение с политикой конфиденциальности")


async def _send_welcome(bot: Bot, chat_id: int) -> None:
    await _remove_privacy_message(bot, chat_id)
    await bot.send_message(
        chat_id=chat_id,
        text=WELCOME_TEXT,
        format="html",
        attachments=welcome_keyboard(),
    )


async def _show_menu(event: MessageCallback) -> None:
    await event.answer(
        new_text="Выберите сервис:",
        attachments=main_menu_keyboard(),
        format="html",
    )


@dp.bot_started()
async def on_bot_started(event: BotStarted) -> None:
    await _send_welcome(event.bot, event.chat_id)


@dp.message_created(CommandStart())
async def on_start(event: MessageCreated) -> None:
    await _send_welcome(event.bot, event.message.recipient.chat_id)


@dp.message_callback()
async def on_callback(event: MessageCallback) -> None:
    payload = event.callback.payload or ""
    if not payload.startswith("cb:"):
        return

    action = payload[3:]
    parts = action.split(":", 1)
    command = parts[0]
    arg = parts[1] if len(parts) > 1 else None

    if command != "privacy":
        chat_id, _ = event.get_ids()
        if chat_id is not None:
            await _remove_privacy_message(event.bot, chat_id)

    if command == "menu":
        await _show_menu(event)
        return

    if command == "privacy":
        await _send_privacy_policy(event)
        return

    if command == "info_services":
        await event.answer(
            new_text=INFO_SERVICES_TEXT,
            attachments=info_services_keyboard(),
            format="html",
        )
        return

    if command == "e_services":
        await event.answer(
            new_text="Услуги в электронном виде:",
            attachments=e_services_keyboard(),
            format="html",
        )
        return

    if command == "appeal":
        await event.answer(
            new_text=APPEAL_TEXT,
            attachments=appeal_keyboard(),
            format="html",
        )
        return

    if command == "quality":
        await event.answer(
            new_text=QUALITY_TEXT,
            attachments=quality_keyboard(),
            format="html",
        )
        return

    if command == "survey":
        await event.answer(
            new_text=SURVEY_TEXT,
            attachments=survey_keyboard(),
            format="html",
        )
        return

    if command == "cspn" and arg is None:
        await event.answer(
            new_text="Выберите муниципальное образование:",
            attachments=municipality_list_keyboard("cspn", get_cspn_offices(), "menu"),
            format="html",
        )
        return

    if command == "cspn" and arg:
        office = find_by_id(get_cspn_offices(), arg)
        if office:
            await event.answer(
                new_text=format_office(office),
                attachments=office_detail_keyboard("cspn"),
                format="html",
            )
        return

    if command == "employment" and arg is None:
        await event.answer(
            new_text="Выберите муниципальное образование:",
            attachments=municipality_list_keyboard(
                "employment", get_employment_centers(), "menu"
            ),
            format="html",
        )
        return

    if command == "employment" and arg:
        office = find_by_id(get_employment_centers(), arg)
        if office:
            await event.answer(
                new_text=format_office(office),
                attachments=office_detail_keyboard("employment"),
                format="html",
            )
        return

    if command == "family" and arg is None:
        await event.answer(
            new_text="Выберите муниципальное образование:",
            attachments=municipality_list_keyboard("family", get_family_centers(), "menu"),
            format="html",
        )
        return

    if command == "family" and arg:
        center = find_by_id(get_family_centers(), arg)
        if center:
            await event.answer(
                new_text=format_family_offices(center.get("offices", [])),
                attachments=office_detail_keyboard("family"),
                format="html",
            )
        return

    logger.warning("Неизвестный callback: %s", payload)


async def _send_privacy_policy(event: MessageCallback) -> None:
    chat_id, _ = event.get_ids()
    if chat_id is None:
        await event.answer(notification="Не удалось определить чат")
        return

    if PRIVACY_POLICY_PATH.exists():
        await _remove_privacy_message(event.bot, chat_id)
        sent = await event.bot.send_message(
            chat_id=chat_id,
            text="Политика конфиденциальности:",
            attachments=[InputMedia(str(PRIVACY_POLICY_PATH))],
        )
        _privacy_messages[chat_id] = sent.message.body.mid
        await event.answer(notification="Документ отправлен")
        return

    await event.answer(
        new_text=(
            "Политика конфиденциальности.\n\n"
            "Поместите файл <code>privacy_policy.pdf</code> в папку "
            "<code>assets/</code> проекта."
        ),
        attachments=welcome_keyboard(),
        format="html",
        notification="Файл политики не найден",
    )
