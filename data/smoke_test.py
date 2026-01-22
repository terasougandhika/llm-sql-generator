from app.db import init_db, run_query

init_db()

df = run_query("""
SELECT c.state, COUNT(*) AS orders, SUM(o.amount) AS revenue
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
GROUP BY c.state
ORDER BY revenue DESC;
""")

print(df)
