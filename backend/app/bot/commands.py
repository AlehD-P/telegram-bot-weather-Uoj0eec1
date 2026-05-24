from __future__ import annotations


def handle_start() -> str:
    return "Welcome to the weather bot. Use /help to see how to request forecasts with /weather."


def handle_help() -> str:
    return (
        "Weather bot usage:\n"
        "• /start - start or refresh your session\n"
        "• /help - show this help message\n"
        "• /weather <city> - get a forecast for a city\n"
        "• /weather - use your saved or shared location\n\n"
        "You can also share a Telegram location to help the bot find your forecast."
    )


def handle_weather(location: str | None = None) -> str:
    if location:
        return f"Weather forecast for {location} is not yet connected to a provider."
    return "Please provide a city name or share your location for a weather forecast."


def handle_unknown() -> str:
    return "Unknown command. Use /help for weather bot commands."
