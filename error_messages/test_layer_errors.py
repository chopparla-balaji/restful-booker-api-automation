from typing import Final
from utils.type_checker import StringType


class TestLayerErrors:

    AUTH_FAILED: Final[StringType] = "Authentication failed"
    RESP_TYPE_NOT_MATCH: Final[StringType] = "Response type did not match"
    REQUEST_RESPONSE_MISMATCH: Final[StringType] = "Request and response do not match"
    INVALID_LIST_ITEM_TYPE: Final[StringType] = (
        "Each item in the list must be a dictionary"
    )
    MISSING_RESPONSE_KEYS: Final[StringType] = (
        "Required keys are missing from the response body"
    )
    ID_REQUIRED: Final[StringType] = "ID must not be null or empty"
    INVALID_ID_TYPE: Final[StringType] = "ID must contain only integer values"
