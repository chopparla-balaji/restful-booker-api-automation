from typing import Final


class StatusCodes:

    STATUS_CODES: Final[dict[str, int]] = {
        "GET": 200,
        "POST": 200,
        "PUT": 200,
        "DELETE": 201,
        "PATCH": 200,
    }
