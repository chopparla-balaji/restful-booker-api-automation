import requests
from typing import Optional
from validations.response_layer import ResponseLayer
from utils.type_checker import StringType, StringDict, DictType, ListDict

class Bookings:

    def __init__(self, session:Optional[requests.Session]=None) -> None:
        self.session = session if session is not None else requests.Session()
        self.response_layer = ResponseLayer()

    def get_bookings(self, full_url:StringType, params:Optional[StringDict]=None, headers:Optional[StringDict]=None) \
            -> DictType | ListDict:
        response = self.session.get(full_url, params=params, headers=headers)
        self.response_layer.validate_response(response)
        return response.json()

    def post_bookings(self, full_url:StringType, data:StringDict, params:Optional[StringDict]=None,
                      headers:Optional[StringDict]=None) -> DictType:
        response = self.session.post(full_url, json=data, params=params, headers=headers)
        self.response_layer.validate_response(response)
        return response.json()

    def update_bookings(self, full_url:StringType, data:StringDict, params:Optional[StringDict]=None,
                        headers:Optional[StringDict]=None) -> DictType:
        response = self.session.put(full_url, json=data, params=params, headers=headers)
        self.response_layer.validate_response(response)
        return response.json()

    def partial_update_bookings(self, full_url:StringType, data:StringDict, params:Optional[StringDict]=None,
                                headers:Optional[StringDict]=None) -> DictType:
        response = self.session.patch(full_url, json=data, params=params, headers=headers)
        self.response_layer.validate_response(response)
        return response.json()

    def delete_bookings(self, full_url:StringType, params:Optional[StringDict]=None,
                        headers:Optional[StringDict]=None) -> None:
        response = self.session.delete(full_url, params=params, headers=headers)
        self.response_layer.validate_response(response)
