from typing import Final
from utils.type_checker import StringType


class Endpoints:

    AUTH: Final[StringType] = "/auth"
    BOOKINGS: Final[StringType] = "/booking"
    BOOKING_ID: StringType = "/booking/{0}"
    BOOKING_CREATE: Final[StringType] = "/booking"
