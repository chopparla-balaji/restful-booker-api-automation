from typing import Final
from utils.type_checker import stringType

class TestLayerErrors:

    AUTH_FAILED: Final[stringType] = "Authentication failed"
    RESP_TYPE_NOT_MATCH: Final[stringType] = "Response type did not match"
    REQUEST_RESPONSE_MISMATCH: Final[stringType] = "Request and response do not match"
    INVALID_LIST_ITEM_TYPE: Final[stringType] = "Each item in the list must be a dictionary"
    MISSING_RESPONSE_KEYS: Final[stringType] = "Required keys are missing from the response body"
    ID_REQUIRED: Final[stringType] = "ID must not be null or empty"
    INVALID_ID_TYPE: Final[stringType] = "ID must contain only integer values"