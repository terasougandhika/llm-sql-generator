import sqlparse

def is_safe_select(sql: str) -> bool:
    parsed = sqlparse.parse(sql)
    if not parsed:
        return False

    stmt = parsed[0]
    first = (stmt.token_first(skip_cm=True) or "").value.upper()

    if first != "SELECT":
        return False

    banned = [
        "INSERT", "UPDATE", "DELETE", "DROP",
        "ALTER", "CREATE", "ATTACH", "COPY"
    ]

    upper_sql = sql.upper()
    return not any(word in upper_sql for word in banned)

def clean_sql(sql: str) -> str:
    s = sql.strip()

    # remove ```sql ``` blocks if present
    if s.startswith("```"):
        s = s.replace("```sql", "").replace("```", "").strip()

    return s.rstrip(";") + ";"
