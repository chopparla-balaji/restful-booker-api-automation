import pytest
from rest_api.rest_apis import RestApis
from utils.endpoints import Endpoints
from utils.constants import DELETE_BOOKING_ID
import requests


@pytest.mark.delete
class TestDeleteBookings:

    def test_delete_bookings(self, auth_session: requests.Session) -> None:
        api = RestApis(auth_session)
        api.delete_request(Endpoints.BOOKING_ID.format(DELETE_BOOKING_ID))
