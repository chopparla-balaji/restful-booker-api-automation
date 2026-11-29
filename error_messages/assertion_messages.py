from typing import Final
from utils.type_checker import stringType

class AssertionMessages:

    AUTH_FAILED:Final[stringType] = "Authentication failed"
    RESP_BODY:Final[stringType] = "Response body should not be empty"
    TOKEN_KEY_MISSING:Final[stringType] = "Token key missing"
    TOKEN_EMPTY:Final[stringType] = "Token should not be empty"