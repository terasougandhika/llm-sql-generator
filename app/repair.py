from app.llm import generate_sql

def repair_sql(model: str, schema_text: str, question: str, bad_sql: str, error: str) -> str:
    prompt = (
        "You previously generated SQL that failed.\n"
        "Fix the SQL for DuckDB.\n"
        "Rules:\n"
        "1) Output ONLY SQL.\n"
        "2) Must be a single SELECT query.\n"
        "3) Use only schema tables/columns.\n"
        "4) Keep intent same.\n\n"
        f"SCHEMA:\n{schema_text}\n\n"
        f"QUESTION:\n{question}\n\n"
        f"FAILED SQL:\n{bad_sql}\n\n"
        f"ERROR:\n{error}\n\n"
        "SQL:"
    )
    # reuse generate_sql by passing the composed prompt as "question"
    return generate_sql(model=model, schema_text="", question=prompt)
