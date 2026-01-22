from app.db import init_db
from app.schema import get_schema_text

init_db()
print(get_schema_text())
