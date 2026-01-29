from utils.exceptions import DataValidationError
class DataValidator:
    def validate(self, record: dict):
        if record["quantity"] < 0:
            raise DataValidationError("Negative quantity")

        if record["amount"] < 0:
            raise DataValidationError("Negative sales amount")
