import requests
from utils.headers import Headers
from utils.endpoints import Endpoints
from utils.constants import TOKEN
from utils.config_reader import ConfigReader
from utils.type_checker import StringDict
from error_messages.assertion_messages import AssertionMessages


class Authentication:

    def auth_token(self) -> str:
        request_body: StringDict = {
            "username": ConfigReader.USERNAME,
            "password": ConfigReader.PASSWORD,
        }
        response = requests.post(
            ConfigReader.BASE_URL + Endpoints.AUTH,
            json=request_body,
            headers=Headers.headers,
        )
        assert response.status_code == 200, AssertionMessages.AUTH_FAILED
        assert response.content, AssertionMessages.RESP_BODY
        response_json = response.json()
        assert TOKEN in response_json.keys(), AssertionMessages.TOKEN_KEY_MISSING
        assert TOKEN in response_json.keys() and len(
            response_json[TOKEN]
        ), AssertionMessages.TOKEN_EMPTY
        return str(response_json[TOKEN])
