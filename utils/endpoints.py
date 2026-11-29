from typing import Final
from utils.type_checker import stringType

class Endpoints:

    AUTH:Final[stringType] = "/auth"
    BOOKINGS:Final[stringType] = "/booking"
    BOOKING_ID: stringType = "/booking/{0}"
    BOOKING_CREATE:Final[stringType] = "/booking"
