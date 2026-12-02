from typing import Final
from utils.type_checker import StringType


class ResponseLayerErrors:

    STATUS_CODE: StringType = (
        "Request failed: Expected status code 200, but received {0}"
    )
    CONTENT_TYPE_NOT_MATCH: Final[StringType] = (
        "Request failed: Expected and received Content-Type do not match."
    )
