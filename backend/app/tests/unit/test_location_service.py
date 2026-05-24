from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.db.base import Base
from app.models import User, UserLocation
from app.services.location_service import LocationService


def test_location_service_can_save_and_load_location() -> None:
    engine = create_engine("sqlite+pysqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    Session = sessionmaker(bind=engine)

    with Session() as session:
        user = User(telegram_user_id=123, username="alice")
        session.add(user)
        session.flush()

        service = LocationService(session)
        service.save_location(user.id, "Warsaw", 52.2297, 21.0122)

        loaded = service.get_saved_location(user.id)

        assert loaded is not None
        assert loaded.label == "Warsaw"
        assert loaded.latitude == "52.2297"
        assert loaded.longitude == "21.0122"
