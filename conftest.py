import pytest
import requests
from typing import Generator
from utils.constants import TOKEN
from authentication.authentication import Authentication


@pytest.fixture(scope="session")
def auth_session() -> Generator[requests.Session, None, None]:
    session = requests.Session()
    token = Authentication().auth_token()
    session.cookies.set(TOKEN, token)
    yield session
    session.close()
