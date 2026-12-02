import requests
from validations.response_layer import ResponseLayer
from utils.type_checker import StringType, StringDict, DictType, ListDict, StringAnyDict


class Bookings:

    def __init__(self, session: requests.Session | None) -> None:
        self.session = session if session is not None else requests.Session()
        self.response_layer = ResponseLayer()

    def get_bookings(
        self,
        full_url: StringType,
        params: StringDict | None = None,
        headers: StringDict | None = None,
    ) -> DictType | ListDict:
        response = self.session.get(full_url, params=params, headers=headers)
        self.response_layer.validate_response(response)
        return response.json()

    def post_bookings(
        self,
        full_url: StringType,
        data: StringAnyDict,
        params: StringDict | None = None,
        headers: StringDict | None = None,
    ) -> StringAnyDict:
        response = self.session.post(
            full_url, json=data, params=params, headers=headers
        )
        self.response_layer.validate_response(response)
        return response.json()

    def update_bookings(
        self,
        full_url: StringType,
        data: StringAnyDict,
        params: StringDict | None = None,
        headers: StringDict | None = None,
    ) -> StringAnyDict:
        response = self.session.put(full_url, json=data, params=params, headers=headers)
        self.response_layer.validate_response(response)
        return response.json()

    def partial_update_bookings(
        self,
        full_url: StringType,
        data: StringAnyDict,
        params: StringDict | None = None,
        headers: StringDict | None = None,
    ) -> StringAnyDict:
        response = self.session.patch(
            full_url, json=data, params=params, headers=headers
        )
        self.response_layer.validate_response(response)
        return response.json()

    def delete_bookings(
        self,
        full_url: StringType,
        params: StringDict | None = None,
        headers: StringDict | None = None,
    ) -> None:
        response = self.session.delete(full_url, params=params, headers=headers)
        self.response_layer.validate_response(response)
