from typing import Final
from utils.type_checker import stringType

DICT_TYPE: Final = dict
LIST_TYPE: Final = list

SPECIFIC_BOOKING_ID: Final[stringType] = "1"
UPDATE_BOOKING_ID: Final[stringType] = "2"
PARTIAL_UPDATE_BOOKING_ID: Final[stringType] = "3"
DELETE_BOOKING_ID: Final[stringType] = "4"

TOKEN:Final[stringType] = "token"

BOOKING_ID:Final[stringType] = "bookingid"
BOOKING: Final[stringType] = "booking"

BOOKING_KEYS: Final[list[stringType]] = ["firstname", "lastname", "totalprice", "depositpaid", "bookingdates"]