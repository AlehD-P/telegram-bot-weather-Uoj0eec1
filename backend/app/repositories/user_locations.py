from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.user_location import UserLocation


class UserLocationRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def get_by_user_id(self, user_id: int) -> UserLocation | None:
        return self.session.scalar(select(UserLocation).where(UserLocation.user_id == user_id))

    def save(self, location: UserLocation) -> UserLocation:
        self.session.add(location)
        self.session.flush()
        return location
