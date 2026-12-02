import pytest
import requests
from rest_api.rest_apis import RestApis
from utils.test_data import TestData
from utils.endpoints import Endpoints
from utils.headers import Headers
from error_messages.test_layer_errors import TestLayerErrors
from utils.constants import UPDATE_BOOKING_ID, BOOKING_KEYS
from utils.type_checker import StringAnyDict


@pytest.mark.put
class TestUpdateBookings:

    def test_update_bookings(self, auth_session: requests.Session) -> None:
        request_body: StringAnyDict = {
            "firstname": TestData.first_name,
            "lastname": TestData.last_name,
            "totalprice": TestData.total_price,
            "depositpaid": TestData.deposit_paid,
            "bookingdates": {
                "checkin": TestData.check_in,
                "checkout": TestData.check_out,
            },
            "additionalneeds": TestData.additional_needs,
        }
        rest_api = RestApis(auth_session)
        response = rest_api.update_request(
            Endpoints.BOOKING_ID.format(UPDATE_BOOKING_ID),
            request_body,
            {},
            Headers.headers,
        )
        assert isinstance(response, dict), TestLayerErrors.RESP_TYPE_NOT_MATCH
        assert request_body == response, TestLayerErrors.REQUEST_RESPONSE_MISMATCH
        get_response = rest_api.get_request(
            Endpoints.BOOKING_ID.format(UPDATE_BOOKING_ID)
        )
        assert isinstance(get_response, dict), TestLayerErrors.RESP_TYPE_NOT_MATCH
        assert all(
            key in get_response for key in BOOKING_KEYS
        ), TestLayerErrors.MISSING_RESPONSE_KEYS
