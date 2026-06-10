"""Точка входа чат-бота Минсоцполитики КО для мессенджера MAX."""

from __future__ import annotations

import asyncio
import logging
import os
import sys

from dotenv import load_dotenv
from maxapi import Bot

from bot.handlers import dp

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


def _get_mode() -> str:
    return os.getenv("BOT_MODE", "polling").lower()


async def run_polling(bot: Bot) -> None:
    logger.info("Запуск в режиме long polling (для разработки)")
    await dp.start_polling(bot)


async def run_webhook(bot: Bot) -> None:
    host = os.getenv("WEBHOOK_HOST", "0.0.0.0")
    port = int(os.getenv("WEBHOOK_PORT", "8080"))
    path = os.getenv("WEBHOOK_PATH", "/webhook")
    webhook_url = os.environ["WEBHOOK_URL"]
    webhook_secret = os.environ["WEBHOOK_SECRET"]

    logger.info("Подписка на webhook: %s", webhook_url)
    await bot.subscribe_webhook(url=webhook_url, secret=webhook_secret)

    logger.info("Webhook-сервер: %s:%s%s", host, port, path)
    await dp.handle_webhook(
        bot=bot,
        host=host,
        port=port,
        path=path,
        secret=webhook_secret,
    )


async def main() -> None:
    load_dotenv()

    if not os.getenv("MAX_BOT_TOKEN"):
        logger.error("Укажите MAX_BOT_TOKEN в файле .env")
        sys.exit(1)

    bot = Bot()
    try:
        me = await bot.get_me()
        username = f"@{me.username}" if me.username else f"id{me.user_id}"
        logger.info("Бот запущен: %s (%s)", me.full_name, username)

        mode = _get_mode()
        if mode == "webhook":
            await run_webhook(bot)
        elif mode == "polling":
            await run_polling(bot)
        else:
            logger.error(
                "Неизвестный BOT_MODE: %s (используйте polling или webhook)", mode
            )
            sys.exit(1)
    finally:
        await bot.close_session()


if __name__ == "__main__":
    asyncio.run(main())
