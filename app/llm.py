import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def generate_sql(model: str, schema_text: str, question: str) -> str:
    system_rules = (
        "You are an expert data assistant that writes SQL for DuckDB.\n"
        "Rules:\n"
        "1) Output ONLY SQL. No markdown. No explanations.\n"
        "2) Use ONLY tables/columns from the provided schema.\n"
        "3) Write exactly ONE query.\n"
        "4) Must be a SELECT query (read-only).\n"
        "5) Prefer simple joins and add LIMIT 50 if results could be large.\n"
    )

    prompt = f"{system_rules}\n\nSCHEMA:\n{schema_text}\n\nQUESTION:\n{question}\n\nSQL:"

    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    r = requests.post(OLLAMA_URL, json=payload, timeout=120)
    r.raise_for_status()
    return r.json().get("response", "").strip()
