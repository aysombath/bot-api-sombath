import logging
import os
from typing import Optional

from dotenv import load_dotenv
from google import generativeai as genai
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters


logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


class FlashClient:
    def __init__(self, api_key: str, model: str = "gemini-2.0-flash") -> None:
        genai.configure(api_key=api_key)
        self._model = genai.GenerativeModel(model)

    def ask(self, prompt: str) -> Optional[str]:
        response = self._model.generate_content(prompt)
        if response and getattr(response, "text", None):
            return response.text
        return None


async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Hi! Send any message and I will answer using Gemini Flash API."
    )


async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Commands:\n"
        "/start - start the bot\n"
        "/help - show this help"
    )


async def on_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (update.message.text or "").strip()
    if not text:
        return

    flash: FlashClient = context.bot_data["flash_client"]

    await update.message.chat.send_action(action="typing")
    try:
        answer = flash.ask(text)
    except Exception as exc:  # noqa: BLE001
        logger.exception("Gemini request failed")
        await update.message.reply_text(f"Flash API error: {exc}")
        return

    if not answer:
        await update.message.reply_text("I could not generate a response. Try again.")
        return

    await update.message.reply_text(answer)


def main() -> None:
    load_dotenv()

    telegram_token = os.getenv("TELEGRAM_BOT_TOKEN")
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    gemini_model = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

    if not telegram_token:
        raise RuntimeError("Missing TELEGRAM_BOT_TOKEN")
    if not gemini_api_key:
        raise RuntimeError("Missing GEMINI_API_KEY")

    app = Application.builder().token(telegram_token).build()
    app.bot_data["flash_client"] = FlashClient(api_key=gemini_api_key, model=gemini_model)

    app.add_handler(CommandHandler("start", start_cmd))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_message))

    logger.info("Bot started")
    app.run_polling()


if __name__ == "__main__":
    main()
