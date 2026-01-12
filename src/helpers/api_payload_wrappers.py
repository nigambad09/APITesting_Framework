class DataPayload():

    @staticmethod
    def create_token_payload():
        payload = {
            "username": "admin",
            "password": "password123"
        }
        return payload

    @staticmethod
    def create_booking_payload():
        payload = {
            "firstname": "Nigam",
            "lastname": "Brown",
            "totalprice": 111,
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2018-01-01",
                "checkout": "2019-01-01"
            },
            "additionalneeds": "Breakfast"
        }
        return payload

    @staticmethod
    def update_payload():
        payload = {
            "firstname": "ytytutuyt",
            "lastname": "ghghghg",
            "totalprice": 111,
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2018-01-01",
                "checkout": "2019-01-01"
            },
            "additionalneeds": "Breakfast"
        }
        return payload
