import pytest
from rest_api.rest_apis import RestApis
from utils.test_data import TestData
from utils.endpoints import Endpoints
from utils.headers import Headers
from error_messages.test_layer_errors import TestLayerErrors
from utils.constants import BOOKING_ID, BOOKING
from utils.type_checker import StringAnyDict
import requests


@pytest.mark.post
class TestCreateBookings:

    def test_create_bookings(self, auth_session: requests.Session) -> None:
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
        response = rest_api.post_request(
            Endpoints.BOOKING_CREATE, request_body, {}, Headers.headers
        )
        assert isinstance(response, dict), TestLayerErrors.RESP_TYPE_NOT_MATCH
        assert request_body == response.get(
            BOOKING
        ), TestLayerErrors.REQUEST_RESPONSE_MISMATCH
        assert BOOKING_ID in response, TestLayerErrors.ID_REQUIRED
        assert isinstance(
            response.get(BOOKING_ID), int
        ), TestLayerErrors.INVALID_ID_TYPE
        get_response = rest_api.get_request(
            Endpoints.BOOKING_ID.format(response.get(BOOKING_ID))
        )
        assert isinstance(get_response, dict), TestLayerErrors.RESP_TYPE_NOT_MATCH
        assert request_body == get_response, TestLayerErrors.REQUEST_RESPONSE_MISMATCH
