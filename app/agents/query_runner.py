from db_connection import db

def is_safe_sql(sql: str) -> bool:
    sql_lower = sql.lower().strip()

    # Only allow SELECT queries
    if not sql_lower.startswith("select"):
        return False

    # Block dangerous keywords
    forbidden = [
        "insert", "update", "delete", "drop",
        "alter", "truncate", "create", "replace"
    ]
    if any(word in sql_lower for word in forbidden):
        return False

    # Prevent multiple statements
    if ";" in sql_lower[:-1]:  # allow only last semicolon
        return False

    return True

def execute_sql(sql: str):
    try:
        if sql == "UNSAFE_TO_ANSWER":
            return {
                "status": "error",
                "message": "Oops! That action could be unsafe. Please try something else."
            }

        if not sql or sql == "CANNOT_ANSWER":
            return {
                "status": "error",
                "message": "Invalid query. Please ask relevant questions."
            }

        # Safety check
        if not is_safe_sql(sql):
            return {
                "status": "error",
                "message": "Sorry! I'm not able to anwser it. Please try rephrasing or clarifying your query for better result. Please note that only data retreival is permissible."
            }

        # Execute query (NO LLM here to minimize token usage and API costing)
        data = db.run(sql)

        return {
            "status": "success",
            "sql": sql,
            "data": data
        }

    except Exception as e:
        print("Execution Error:", str(e))

        return {
            "status": "error",
            "message": "Sorry! I'm not able to anwser it. Please try rephrasing or clarifying your query for better result."
        }
