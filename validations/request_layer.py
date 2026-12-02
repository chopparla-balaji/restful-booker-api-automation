from error_messages.request_layer_errors import RequestLayerErrors
from utils.exceptions import raise_exception
from utils.type_checker import StringType, StringDict, StringAnyDict


class RequestLayer:

    def validate_request_data(
        self,
        endpoint: StringType | None = None,
        params: StringDict | None = None,
        headers: StringDict | None = None,
    ) -> None:
        if endpoint is None:
            raise_exception(RequestLayerErrors.URL_EMPTY)
        if params and not isinstance(params, dict):
            raise_exception(RequestLayerErrors.PARAM_TYPE)
        if (
            params
            and isinstance(params, dict)
            and any(not len(param) or not len(params[param]) for param in params)
        ):
            raise_exception(RequestLayerErrors.PARAM_LENGTH)
        if headers and not isinstance(headers, dict):
            raise_exception(RequestLayerErrors.HEADERS_TYPE)
        if (
            headers
            and isinstance(headers, dict)
            and any(not len(header) or not len(headers[header]) for header in headers)
        ):
            raise_exception(RequestLayerErrors.HEADERS_LENGTH)

    def validate_request_payload(
        self,
        endpoint: StringType,
        data: StringAnyDict,
        params: StringDict | None = None,
        headers: StringDict | None = None,
    ) -> None:
        self.validate_request_data(endpoint, params, headers)
        if data and not isinstance(data, dict):
            raise_exception(RequestLayerErrors.DATA_ERR)
