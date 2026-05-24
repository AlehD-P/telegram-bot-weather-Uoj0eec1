from __future__ import annotations

from sqlalchemy.orm import Session

from app.models.user_location import UserLocation
from app.repositories.user_locations import UserLocationRepository


class LocationService:
    def __init__(self, session: Session) -> None:
        self.repository = UserLocationRepository(session)

    def get_saved_location(self, user_id: int) -> UserLocation | None:
        return self.repository.get_by_user_id(user_id)

    def save_location(self, user_id: int, label: str | None, latitude: float, longitude: float) -> UserLocation:
        return self.repository.save(
            UserLocation(
                user_id=user_id,
                label=label,
                latitude=str(latitude),
                longitude=str(longitude),
            )
        )
