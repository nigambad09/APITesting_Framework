import json
import os
import pytest
from jsonschema import validate
from jsonschema.exceptions import ValidationError


class BaseValidator(object):
    def load_schema(self):
        path = r"C:\Users\Computer HuB\PycharmProjects\ApiTestingFrameworkTest\test\schema\booking_schema.json"
        with open(path, 'r') as file:
            schema = json.load(file)
            return schema

    def validate_schema(self, response_json):
        try:
            validate(instance=response_json, schema=self.load_schema())
        except ValidationError as e:
            pytest.fail(f"Schema validation failed: {e.message}")
