import json
from sqlalchemy.types import TypeDecorator, Text

class JSONEncodedDict(TypeDecorator):
    """Custom type to store Python lists as JSON in SQLite/Postgres."""
    impl = Text

    def process_bind_param(self, value, dialect):
        if value is None:
            return "[]"
        return json.dumps(value)

    def process_result_value(self, value, dialect):
        if value is None:
            return []
        return json.loads(value)