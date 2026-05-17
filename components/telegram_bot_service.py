import asyncio
import logging
from typing import Iterator, Optional

from telegram import BotCommand, Update
from telegram.constants import ChatAction
from telegram.ext import (
    Application,
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

logger = logging.getLogger(__name__)

TELEGRAM_SAFE_MESSAGE_LENGTH = 3900

SUPPORTED_LANGUAGES = {
    "en": "English",
    "hi": "Hindi",
    "bn": "Bengali",
    "te": "Telugu",
    "mr": "Marathi",
    "ta": "Tamil",
    "gu": "Gujarati",
    "kn": "Kannada",
    "ml": "Malayalam",
    "pa": "Punjabi",
    "or": "Odia",
    "as": "Assamese",
}


class TelegramRAGService:
    def __init__(self):
        from components.chatbot import GovernmentChatbot
        from components.language_handler import LanguageHandler

        self.chatbot = GovernmentChatbot()
        self.language_handler = LanguageHandler()
        self._generation_lock = asyncio.Lock()

    async def generate_reply(self, user_text: str, preferred_language: Optional[str]) -> str:
        async with self._generation_lock:
            return await asyncio.to_thread(
                self._generate_reply_sync,
                user_text,
                preferred_language,
            )

    def _generate_reply_sync(self, user_text: str, preferred_language: Optional[str]) -> str:
        target_language = preferred_language or self.language_handler.detect_language(user_text)
        if target_language not in SUPPORTED_LANGUAGES:
            target_language = "en"

        rag_query = user_text
        if target_language != "en":
            rag_query = self.language_handler.translate_text(
                user_text,
                source_lang=target_language,
                target_lang="en",
            )

        reply = self.chatbot.generate_answer(rag_query)

        if target_language != "en":
            reply = self.language_handler.translate_text(
                reply,
                source_lang="en",
                target_lang=target_language,
            )

        return reply


def split_telegram_message(text: str) -> Iterator[str]:
    remaining = (text or "").strip()
    if not remaining:
        yield "I could not generate an answer. Please try again."
        return

    while len(remaining) > TELEGRAM_SAFE_MESSAGE_LENGTH:
        split_at = remaining.rfind("\n\n", 0, TELEGRAM_SAFE_MESSAGE_LENGTH)
        if split_at < TELEGRAM_SAFE_MESSAGE_LENGTH // 2:
            split_at = remaining.rfind("\n", 0, TELEGRAM_SAFE_MESSAGE_LENGTH)
        if split_at < TELEGRAM_SAFE_MESSAGE_LENGTH // 2:
            split_at = remaining.rfind(" ", 0, TELEGRAM_SAFE_MESSAGE_LENGTH)
        if split_at <= 0:
            split_at = TELEGRAM_SAFE_MESSAGE_LENGTH

        chunk = remaining[:split_at].strip()
        if chunk:
            yield chunk
        remaining = remaining[split_at:].strip()

    if remaining:
        yield remaining


def _service(context: ContextTypes.DEFAULT_TYPE) -> TelegramRAGService:
    return context.application.bot_data["rag_service"]


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.effective_message:
        return

    context.user_data.pop("language", None)
    await update.effective_message.reply_text(
        "Namaste! Send me any question about Indian government schemes.\n\n"
        "Examples:\n"
        "- How can I apply for PM-KISAN?\n"
        "- What documents are needed for Ayushman Bharat?\n"
        "- Which schemes are useful for rural women?\n\n"
        "Use /language hi to force Hindi replies, or /language auto for auto-detect."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.effective_message:
        return

    await update.effective_message.reply_text(
        "Ask a clear question about a government scheme, eligibility, documents, "
        "benefits, or application steps.\n\n"
        "Commands:\n"
        "/start - Restart the chat\n"
        "/language - See or change reply language\n"
        "/help - Show this help"
    )


async def language_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.effective_message:
        return

    if not context.args:
        current = context.user_data.get("language", "auto")
        languages = ", ".join(f"{code}={name}" for code, name in SUPPORTED_LANGUAGES.items())
        await update.effective_message.reply_text(
            f"Current reply language: {current}\n\n"
            f"Use /language auto for auto-detect, or choose one:\n{languages}"
        )
        return

    requested_language = context.args[0].strip().lower()
    if requested_language in {"auto", "detect"}:
        context.user_data.pop("language", None)
        await update.effective_message.reply_text("Reply language set to auto-detect.")
        return

    if requested_language not in SUPPORTED_LANGUAGES:
        await update.effective_message.reply_text(
            "Unsupported language code. Send /language to see available options."
        )
        return

    context.user_data["language"] = requested_language
    await update.effective_message.reply_text(
        f"Reply language set to {SUPPORTED_LANGUAGES[requested_language]}."
    )


async def handle_text_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.effective_message
    chat = update.effective_chat
    if not message or not chat or not message.text:
        return

    user_text = message.text.strip()
    if not user_text:
        await message.reply_text("Please send a question about a government scheme.")
        return

    await context.bot.send_chat_action(chat_id=chat.id, action=ChatAction.TYPING)

    try:
        reply = await _service(context).generate_reply(
            user_text,
            context.user_data.get("language"),
        )
    except Exception:
        logger.exception("Telegram RAG reply failed")
        await message.reply_text(
            "Sorry, I could not prepare an answer right now. Please try again."
        )
        return

    for chunk in split_telegram_message(reply):
        await message.reply_text(chunk)


async def unknown_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.effective_message:
        await update.effective_message.reply_text(
            "I did not recognize that command. Send /help for available commands."
        )


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.exception("Unhandled Telegram update error", exc_info=context.error)


async def post_init(application: Application) -> None:
    await application.bot.set_my_commands(
        [
            BotCommand("start", "Start the RAG chatbot"),
            BotCommand("language", "Set reply language"),
            BotCommand("help", "Show help"),
        ]
    )


def build_application(token: str) -> Application:
    logger.info("Loading RAG chatbot for Telegram...")

    application = ApplicationBuilder().token(token).post_init(post_init).build()
    application.bot_data["rag_service"] = TelegramRAGService()

    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("language", language_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text_message))
    application.add_handler(MessageHandler(filters.COMMAND, unknown_command))
    application.add_error_handler(error_handler)

    return application


def run_telegram_bot(token: str) -> None:
    application = build_application(token)
    logger.info("Telegram RAG bot is running. Press Ctrl+C to stop.")
    application.run_polling(allowed_updates=Update.ALL_TYPES)
