import pytest
from app import app, reset_data


@pytest.fixture(autouse=True)
def clear_data():
    """
    Har test se pehle data reset karne ke liye.
    """
    reset_data()
    yield


@pytest.fixture
def client():
    """
    Flask test client jo hum APIs hit karne ke liye use karenge.
    """
    app.testing = True
    with app.test_client() as client:
        yield client
