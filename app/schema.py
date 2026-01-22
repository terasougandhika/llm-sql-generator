from app.db import get_conn

def get_schema_text() -> str:
    conn = get_conn()
    rows = conn.execute("""
        SELECT table_name, column_name, data_type
        FROM information_schema.columns
        WHERE table_schema = 'main'
        ORDER BY table_name, ordinal_position;
    """).fetchall()
    conn.close()

    lines = []
    current_table = None

    for table, column, dtype in rows:
        if table != current_table:
            lines.append(f"\nTABLE {table}:")
            current_table = table
        lines.append(f"  - {column} ({dtype})")

    return "\n".join(lines).strip()
