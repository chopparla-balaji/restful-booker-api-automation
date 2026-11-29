from rest_api.rest_apis import RestApis
from utils.endpoints import Endpoints
from utils.type_checker import intType
from error_messages.test_layer_errors import TestLayerErrors
from utils.constants import LIST_TYPE, BOOKING_ID, DICT_TYPE, SPECIFIC_BOOKING_ID, BOOKING_KEYS

class TestGetBookings:

    def test_get_bookings(self, auth_session) -> None:
        api = RestApis(auth_session)
        response = api.get_request(endpoint=Endpoints.BOOKINGS)
        assert isinstance(response, LIST_TYPE), TestLayerErrors.RESP_TYPE_NOT_MATCH
        assert all(isinstance(details, DICT_TYPE) for details in response), TestLayerErrors.INVALID_LIST_ITEM_TYPE
        assert all(isinstance(details.get(BOOKING_ID), intType) for details in response), TestLayerErrors.INVALID_ID_TYPE

    def test_get_specific_bookings(self, auth_session) -> None:
        api = RestApis(auth_session)
        response = api.get_request(endpoint=Endpoints.BOOKINGS + "/" + SPECIFIC_BOOKING_ID)
        assert isinstance(response, DICT_TYPE), TestLayerErrors.RESP_TYPE_NOT_MATCH
        assert all(key in response for key in BOOKING_KEYS), TestLayerErrors.MISSING_RESPONSE_KEYS
