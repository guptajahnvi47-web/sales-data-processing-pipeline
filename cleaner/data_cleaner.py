class DataCleaner:
    def clean(self, record: dict) -> dict:
        record = {k.strip().lower(): v for k, v in record.items()}

        record["quantity"] = int(record.get("quantity", 0) or 0)
        record["amount"] = float(record.get("amount", 0) or 0)

        record["country"] = record.get("country", "Unknown").title()

        return record
