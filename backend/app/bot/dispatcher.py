from __future__ import annotations

from app.bot.commands import handle_help, handle_start, handle_unknown, handle_weather
from app.bot.schemas import TelegramUpdate


class Dispatcher:
    def dispatch(self, update: TelegramUpdate) -> str:
        message = update.message
        command = (message.text or "").strip() if message else ""
        location = None
        if message and message.location:
            lat = message.location.get("latitude")
            lon = message.location.get("longitude")
            if lat is not None and lon is not None:
                location = f"{lat},{lon}"
        if command.startswith("/"):
            parts = command.split(maxsplit=1)
            command = parts[0]
            argument = parts[1].strip() if len(parts) > 1 else ""
        else:
            argument = ""

        match command:
            case "/start":
                return handle_start()
            case "/help":
                return handle_help()
            case "/weather":
                return handle_weather(argument or location)
            case _:
                return handle_unknown()
