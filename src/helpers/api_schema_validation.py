
class ApiSchemaValidation():
    @staticmethod
    def schema_validation(self,file_path):
        with open(file_path, 'r') as file:
            data = json.load(file)
            return data





