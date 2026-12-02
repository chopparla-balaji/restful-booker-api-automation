from validations.request_layer import RequestLayer
from services.bookings_service import Bookings
from utils.config_reader import ConfigReader
from utils.type_checker import StringType, StringDict, DictType, ListDict, StringAnyDict
import requests


class RestApis:

    def __init__(self, session: requests.Session | None) -> None:
        self.session = session if session is not None else requests.Session()
        self.request_layer = RequestLayer()
        self.bookings = Bookings(self.session)

    def get_request(
        self,
        endpoint: StringType,
        params: StringDict | None = None,
        headers: StringDict | None = None,
    ) -> DictType | ListDict:
        self.request_layer.validate_request_data(endpoint, params, headers)
        return self.bookings.get_bookings(
            ConfigReader.BASE_URL + endpoint, params, headers
        )

    def post_request(
        self,
        endpoint: StringType,
        data: StringAnyDict,
        params: StringDict | None = None,
        headers: StringDict | None = None,
    ) -> StringAnyDict:
        self.request_layer.validate_request_payload(endpoint, data, params, headers)
        return self.bookings.post_bookings(
            ConfigReader.BASE_URL + endpoint, data, params, headers
        )

    def update_request(
        self,
        endpoint: StringType,
        data: StringAnyDict,
        params: StringDict | None = None,
        headers: StringDict | None = None,
    ) -> StringAnyDict:
        self.request_layer.validate_request_payload(endpoint, data, params, headers)
        return self.bookings.update_bookings(
            ConfigReader.BASE_URL + endpoint, data, params, headers
        )

    def partial_update_request(
        self,
        endpoint: StringType,
        data: StringAnyDict,
        params: StringDict | None = None,
        headers: StringDict | None = None,
    ) -> StringAnyDict:
        self.request_layer.validate_request_payload(endpoint, data, params, headers)
        return self.bookings.partial_update_bookings(
            ConfigReader.BASE_URL + endpoint, data, params, headers
        )

    def delete_request(
        self,
        endpoint: StringType,
        params: StringDict | None = None,
        headers: StringDict | None = None,
    ) -> None:
        self.request_layer.validate_request_data(endpoint, params, headers)
        self.bookings.delete_bookings(ConfigReader.BASE_URL + endpoint, params, headers)
