from typing import Final
from utils.type_checker import stringType


class ResponseLayerErrors:

    STATUS_CODE: stringType = "Request failed: Expected status code 200, but received {0}"
    CONTENT_TYPE_NOT_MATCH: Final[stringType] = "Request failed: Expected and received Content-Type do not match."