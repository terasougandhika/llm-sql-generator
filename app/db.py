import duckdb
from pathlib import Path

DB_PATH = Path("app/demo.duckdb")

def get_conn():
    return duckdb.connect(str(DB_PATH))

def init_db():
    conn = get_conn()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER,
            name VARCHAR,
            state VARCHAR
        );
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER,
            customer_id INTEGER,
            order_date DATE,
            amount DOUBLE
        );
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS run_logs (
            ts TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            question VARCHAR,
            model VARCHAR,
            sql VARCHAR,
            status VARCHAR,
            error VARCHAR
        );
    """)

    # Seed only if empty
    if conn.execute("SELECT COUNT(*) FROM customers").fetchone()[0] == 0:
        conn.execute("""
            INSERT INTO customers VALUES
            (1,'Asha','NY'),
            (2,'Sai','NJ'),
            (3,'Mina','CA'),
            (4,'John','TX');
        """)
        conn.execute("""
            INSERT INTO orders VALUES
            (101,1,'2025-12-10',120.5),
            (102,1,'2025-12-20',80.0),
            (103,2,'2026-01-05',210.0),
            (104,3,'2026-01-07',50.0),
            (105,4,'2026-01-09',300.0);
        """)
    conn.close()

def run_query(sql: str):
    conn = get_conn()
    df = conn.execute(sql).df()
    conn.close()
    return df
def log_run(question: str, model: str, sql: str, status: str, error: str = ""):
    conn = get_conn()
    conn.execute(
        "INSERT INTO run_logs(question, model, sql, status, error) VALUES (?, ?, ?, ?, ?)",
        [question, model, sql, status, error]
    )
    conn.close()

