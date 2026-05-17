import logging
import os

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover - allows a clear token error before deps install
    load_dotenv = None


def main():
    if load_dotenv:
        load_dotenv()

    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise SystemExit(
            "Missing TELEGRAM_BOT_TOKEN. Add it to .env or set it in your shell, "
            "then run: python telegram_bot.py"
        )

    logging.basicConfig(
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        level=os.getenv("LOG_LEVEL", "INFO").upper(),
    )

    from components.telegram_bot_service import run_telegram_bot

    run_telegram_bot(token)


if __name__ == "__main__":
    main()
