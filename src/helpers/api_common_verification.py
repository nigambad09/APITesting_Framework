class CommonVerification():
    @staticmethod
    def verify_status_code(self, response, expected_code):
        assert response.status_code == expected_code
