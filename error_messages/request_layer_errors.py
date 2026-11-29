from typing import Final
from utils.type_checker import stringType

class RequestLayerErrors:

    URL_EMPTY:Final[stringType]  = "url cannot be None"
    PARAM_TYPE:Final[stringType] = "params must be contains key and value"
    PARAM_LENGTH:Final[stringType] = "params length must be greater than 0"
    HEADERS_TYPE:Final[stringType] = "headers must be contains key and value"
    HEADERS_LENGTH:Final[stringType] = "headers length must be greater than 0"
    DATA_ERR:Final[stringType] = "data must be contains key and value"