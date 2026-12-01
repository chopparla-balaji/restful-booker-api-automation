from rest_api.rest_apis import RestApis
from utils.endpoints import Endpoints
from utils.type_checker import IntType
import requests
from utils.type_checker import DictType, ListType
from error_messages.test_layer_errors import TestLayerErrors
from utils.constants import BOOKING_ID, SPECIFIC_BOOKING_ID, BOOKING_KEYS

class TestGetBookings:

    def test_get_bookings(self, auth_session:requests.Session) -> None:
        api = RestApis(auth_session)
        response = api.get_request(endpoint=Endpoints.BOOKINGS)
        assert isinstance(response, ListType), TestLayerErrors.RESP_TYPE_NOT_MATCH
        assert all(isinstance(details, DictType) for details in response), TestLayerErrors.INVALID_LIST_ITEM_TYPE
        assert all(isinstance(details.get(BOOKING_ID), IntType) for details in response), TestLayerErrors.INVALID_ID_TYPE

    def test_get_specific_bookings(self, auth_session:requests.Session) -> None:
        api = RestApis(auth_session)
        response = api.get_request(endpoint=Endpoints.BOOKINGS + "/" + SPECIFIC_BOOKING_ID)
        assert isinstance(response, DictType), TestLayerErrors.RESP_TYPE_NOT_MATCH
        assert all(key in response for key in BOOKING_KEYS), TestLayerErrors.MISSING_RESPONSE_KEYS
