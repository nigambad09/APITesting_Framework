import json

import pytest
import requests
from src.constants.api_constants_url import *
from src.helpers.api_payload_wrappers import *
from src.helpers.api_common_verification import *
from src.utils.utild import *
from jsonschema import validate
from jsonschema import exceptions
from src.helpers.api_base_validation import BaseValidator


class TestCrud(BaseValidator):
    def test_create_token(self):
        response = requests.post(url=create_token_url(),
                                 headers=APIUtilsConstant.common_header_json_json(),
                                 auth=None,
                                 data=json.dumps(DataPayload.create_token_payload())
                                 )
        CommonVerification.verify_status_code(self, response=response, expected_code=200)

    def test_createbooking(self):
        response = requests.post(url=create_booking(),
                                 headers=APIUtilsConstant.common_header_json_json(),
                                 auth=None,
                                 data=json.dumps(DataPayload.create_booking_payload())
                                 )
        print(response.status_code)
        CommonVerification.verify_status_code(self, response=response, expected_code=200)
        # self.validate_schema(response.json())

    def test_bookingId_details(self):
        response = requests.get(url=get_booking_details(),
                                headers=APIUtilsConstant.common_header_json_json(),
                                auth=None
                                )
        print(response.status_code)
        print(response.json())
        CommonVerification.verify_status_code(self, response=response, expected_code=200)

    def test_update_details(self):
        response = requests.get(url=get_put_details(),
                                headers=APIUtilsConstant.common_header_json_json(),
                                auth=None,
                                data=json.dumps(DataPayload.update_payload()))
        print(response.status_code)
        CommonVerification.verify_status_code(self, response=response, expected_code=200)
