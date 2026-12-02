from typing import Final
from utils.type_checker import StringType

SPECIFIC_BOOKING_ID: Final[StringType] = "1"
UPDATE_BOOKING_ID: Final[StringType] = "2"
PARTIAL_UPDATE_BOOKING_ID: Final[StringType] = "3"
DELETE_BOOKING_ID: Final[StringType] = "4"

TOKEN: Final[StringType] = "token"

BOOKING_ID: Final[StringType] = "bookingid"
BOOKING: Final[StringType] = "booking"

BOOKING_KEYS: Final[list[StringType]] = [
    "firstname",
    "lastname",
    "totalprice",
    "depositpaid",
    "bookingdates",
]
