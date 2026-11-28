import pytest
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session

from backend.app.core.config import settings
from backend.app.db.database import Base
from backend.app.models.course_purchase import CoursePurchase
from backend.app.models.wallet_transaction import WalletTransaction

from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.db.session import get_db

@pytest.fixture
def test_engine():
    database_name = make_url(settings.test_database_url).database or ''
    if not database_name.endswith('_test'):
        raise RuntimeError('TEST_DATABASE_URL must point to a database ending in _test')
    engine = create_engine(settings.test_database_url)

    Base.metadata.create_all(engine)

    yield engine

    Base.metadata.drop_all(engine)
    engine.dispose()

@pytest.fixture
def db_session(test_engine):
    with Session(test_engine) as session:
        yield session


@pytest.fixture
def client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()




    


