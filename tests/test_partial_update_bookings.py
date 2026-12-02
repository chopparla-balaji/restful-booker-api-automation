import pytest
import requests
from rest_api.rest_apis import RestApis
from utils.test_data import TestData
from utils.endpoints import Endpoints
from utils.headers import Headers
from error_messages.test_layer_errors import TestLayerErrors
from utils.constants import PARTIAL_UPDATE_BOOKING_ID
from utils.type_checker import StringAnyDict
from copy import deepcopy


@pytest.mark.patch
class TestPartialUpdateBookings:

    def test_partial_update_bookings(self, auth_session: requests.Session) -> None:
        request_body: StringAnyDict = {"firstname": TestData.first_name}
        rest_api = RestApis(auth_session)
        response = rest_api.partial_update_request(
            Endpoints.BOOKING_ID.format(PARTIAL_UPDATE_BOOKING_ID),
            request_body,
            {},
            Headers.headers,
        )
        assert isinstance(response, dict), TestLayerErrors.RESP_TYPE_NOT_MATCH
        assert all(
            response[fields] == request_body[fields]
            for fields in request_body
            if not isinstance(request_body[fields], dict)
        ), TestLayerErrors.REQUEST_RESPONSE_MISMATCH
        clone_request_body = deepcopy(request_body)
        while any(
            isinstance(clone_request_body[fields], dict)
            for fields in clone_request_body
        ):
            for fields in clone_request_body:
                if isinstance(clone_request_body[fields], dict):
                    assert (
                        clone_request_body[fields] == request_body[fields]
                    ), TestLayerErrors.REQUEST_RESPONSE_MISMATCH
                    clone_request_body = clone_request_body[fields]
