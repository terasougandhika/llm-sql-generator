from app.db import init_db
from app.schema import get_schema_text
from app.llm import generate_sql
from app.sql_guard import clean_sql, is_safe_select

init_db()
schema = get_schema_text()

question = "Show total revenue by state, highest to lowest."
raw_sql = generate_sql(model="llama3.1", schema_text=schema, question=question)
sql = clean_sql(raw_sql)

print("QUESTION:", question)
print("\nRAW:\n", raw_sql)
print("\nCLEAN:\n", sql)
print("\nSAFE SELECT?", is_safe_select(sql))
