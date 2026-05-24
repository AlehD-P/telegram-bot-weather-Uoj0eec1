from __future__ import annotations

from app.bot.dispatcher import Dispatcher
from app.db.session import SessionLocal
from app.models.user import User
from app.repositories.users import UserRepository
from app.services.location_service import LocationService
from app.services.weather_provider import OpenMeteoWeatherProvider


class BotService:
    def __init__(self) -> None:
        self.dispatcher = Dispatcher()
        self.weather_provider = OpenMeteoWeatherProvider()

    def handle_update(self, update) -> str:
        message = getattr(update, "message", None)
        text = getattr(message, "text", None) or ""
        user = getattr(message, "from_user", None)

        if message is None or user is None:
            return self.dispatcher.dispatch(update)

        with SessionLocal() as session:
            user_repository = UserRepository(session)
            location_service = LocationService(session)

            db_user = user_repository.get_by_telegram_user_id(user.id)
            if db_user is None:
                db_user = user_repository.save(User(telegram_user_id=user.id, username=user.username))

            if text.startswith("/weather "):
                location = text.split(maxsplit=1)[1].strip()
                if "," not in location:
                    latitude, longitude, resolved_name = self.weather_provider.geocode_city(location)
                    location = f"{latitude},{longitude}"
                    location_service.save_location(db_user.id, resolved_name, latitude, longitude)
                    forecast = self.weather_provider.get_forecast(location)
                    return f"{resolved_name}: {forecast.summary}"

                latitude_str, longitude_str = location.split(",", 1)
                forecast = self.weather_provider.get_forecast(location)
                location_service.save_location(db_user.id, location, float(latitude_str), float(longitude_str))
                return forecast.summary

            if text.strip() == "/weather":
                saved_location = location_service.get_saved_location(db_user.id)
                if saved_location is not None:
                    location = f"{saved_location.latitude},{saved_location.longitude}"
                    forecast = self.weather_provider.get_forecast(location)
                    return f"{saved_location.label or 'Saved location'}: {forecast.summary}"

        return self.dispatcher.dispatch(update)
