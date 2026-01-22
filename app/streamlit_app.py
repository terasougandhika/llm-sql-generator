import sys
from pathlib import Path

# Ensure project root is on PYTHONPATH so `import app...` works in Streamlit
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st
from app.db import init_db, run_query, log_run
from app.schema import get_schema_text
from app.llm import generate_sql
from app.sql_guard import clean_sql, is_safe_select
from app.repair import repair_sql

st.set_page_config(page_title="LLM SQL Generator (Local)", layout="wide")

# Init DB and schema
init_db()
schema_text = get_schema_text()

st.title("🧠 LLM-Powered SQL Generator (Local + Free)")
st.caption("Ask in English → Local LLM generates SQL → DuckDB runs it. No paid APIs.")

with st.expander("📚 Database Schema", expanded=False):
    st.code(schema_text)

col1, col2 = st.columns([2, 1])

with col2:
    model = st.selectbox("Ollama model", ["llama3.1", "mistral"], index=0)
    st.info("Make sure Ollama is running locally. If needed: `ollama serve`")

with col1:
    question = st.text_input(
        "Ask a question",
        value="Show total revenue by state, highest to lowest."
    )

run_btn = st.button("Generate SQL & Run", type="primary")

if run_btn:
    # Generate initial SQL
    with st.spinner("Generating SQL with local LLM..."):
        raw_sql = generate_sql(model=model, schema_text=schema_text, question=question)
        sql = clean_sql(raw_sql)

    attempts = 0
    max_attempts = 3  # 1 initial + 2 auto-repairs
    last_error = ""

    while attempts < max_attempts:
        attempts += 1

        st.subheader(f"Attempt {attempts}")
        st.code(sql, language="sql")

        if not is_safe_select(sql):
            log_run(question, model, sql, "blocked", "Non-SELECT blocked")
            st.error("Blocked: Only safe SELECT queries are allowed.")
            break

        try:
            with st.spinner("Running query in DuckDB..."):
                df = run_query(sql)
            log_run(question, model, sql, "success", "")
            st.subheader("Results")
            st.dataframe(df, use_container_width=True)
            break

        except Exception as e:
            last_error = str(e)
            log_run(question, model, sql, "error", last_error)
            st.warning(f"Query failed: {last_error}")

            if attempts < max_attempts:
                with st.spinner("Auto-repairing SQL..."):
                    raw_fix = repair_sql(model, schema_text, question, sql, last_error)
                    sql = clean_sql(raw_fix)
            else:
                st.error("Failed after retries. Try rephrasing your question.")
