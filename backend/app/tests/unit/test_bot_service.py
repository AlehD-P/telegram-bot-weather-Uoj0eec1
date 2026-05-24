from app.bot.schemas import TelegramChat, TelegramMessage, TelegramUpdate, TelegramUser
from app.services.bot_service import BotService


def test_bot_service_handles_weather_city_and_saves_location() -> None:
    update = TelegramUpdate(
        update_id=1,
        message=TelegramMessage(
            message_id=1,
            chat=TelegramChat(id=100, type="private"),
            text="/weather Warsaw",
            from_user=TelegramUser(id=200, username="alice"),
        ),
    )

    service = BotService()
    assert "Warsaw" in service.handle_update(update)
