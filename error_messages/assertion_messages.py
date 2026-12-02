from typing import Final
from utils.type_checker import StringType


class AssertionMessages:

    AUTH_FAILED: Final[StringType] = "Authentication failed"
    RESP_BODY: Final[StringType] = "Response body should not be empty"
    TOKEN_KEY_MISSING: Final[StringType] = "Token key missing"
    TOKEN_EMPTY: Final[StringType] = "Token should not be empty"
