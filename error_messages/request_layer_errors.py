from typing import Final
from utils.type_checker import StringType


class RequestLayerErrors:

    URL_EMPTY: Final[StringType] = "url cannot be None"
    PARAM_TYPE: Final[StringType] = "params must be contains key and value"
    PARAM_LENGTH: Final[StringType] = "params length must be greater than 0"
    HEADERS_TYPE: Final[StringType] = "headers must be contains key and value"
    HEADERS_LENGTH: Final[StringType] = "headers length must be greater than 0"
    DATA_ERR: Final[StringType] = "data must be contains key and value"
