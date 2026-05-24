from app.bot.commands import handle_help, handle_start, handle_unknown, handle_weather
from app.bot.dispatcher import Dispatcher
from app.bot.schemas import TelegramChat, TelegramMessage, TelegramUpdate, TelegramUser


def test_help_command_shows_usage() -> None:
    help_text = handle_help()

    assert "Weather bot usage:" in help_text
    assert "/start - start or refresh your session" in help_text
    assert "/help - show this help message" in help_text
    assert "/weather <city> - get a forecast for a city" in help_text


def test_weather_command_prompts_for_location_when_missing() -> None:
    assert "Please provide a city name" in handle_weather()


def test_dispatcher_routes_start_command() -> None:
    update = TelegramUpdate(
        update_id=1,
        message=TelegramMessage(
            message_id=10,
            chat=TelegramChat(id=100, type="private"),
            text="/start",
            from_user=TelegramUser(id=200, username="alice"),
        ),
    )

    assert Dispatcher().dispatch(update) == handle_start()


def test_dispatcher_routes_weather_command_with_location_argument() -> None:
    update = TelegramUpdate(
        update_id=2,
        message=TelegramMessage(
            message_id=11,
            chat=TelegramChat(id=100, type="private"),
            text="/weather Warsaw",
            from_user=TelegramUser(id=200, username="alice"),
        ),
    )

    assert "Warsaw" in Dispatcher().dispatch(update)


def test_dispatcher_routes_weather_command_with_coordinates() -> None:
    update = TelegramUpdate(
        update_id=3,
        message=TelegramMessage(
            message_id=12,
            chat=TelegramChat(id=100, type="private"),
            text="/weather 52.2297,21.0122",
            from_user=TelegramUser(id=200, username="alice"),
        ),
    )

    assert "52.2297,21.0122" in Dispatcher().dispatch(update)


def test_other_commands_still_return_text() -> None:
    assert handle_unknown()
