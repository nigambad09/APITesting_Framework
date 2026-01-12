
class APIUtilsConstant():

    @staticmethod
    def common_header_json_json():
        header = {"Content-Type" : "application/json"}
        return header

    @staticmethod
    def common_header_json_xml():
        header = {"Content-Type": "application/xml"}
        return header
    @staticmethod
    def put_update_json():
        header = {"Content-Type": "application/xml",
                  "Accept" : "application/json",
                  "Cookie" : "token=<544ead9d94665f2>",
                    "Authorization":"Basic YWRtaW46cGFzc3dvcmQxMjM="
                  }
