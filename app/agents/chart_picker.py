from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from llm import llm
from db_connection import db
import json
import re

CHART_PICKER_PROMPT = """
You are a data visualization expert.

Given:
User Question: {question}
Sql: {sql}
Sql Result: {data}

Choose the best chart type compatible with Rechart library of reactjs such as:
"bar_chart", "line_chart", "pie_chart", "card", "table" etc

General Rules:
- Single value → card
- Time-based → line_chart
- Category comparison → bar_chart
- Proportions → pie_chart

Also format data for chart.

Return JSON:
{{
  "chart_type": "...",
  "confidence": 0-1,
  "data": [...]
}}

IMPORTANT: DO NOT use markdown or backticks.

For example:- If the data contains
Sql = "SELECT year, AVG(price) as avg_price FROM vehicle GROUP BY year"
Sql Result = [(2018, 20000), (2019, 22000)]
Then the JSON to be returned must be formatted like
{{
  "chart_type": "...",
  "confidence": 0-1,
  "data": [
    {{"year": 2018, "avg_price": 20000}},
    {{"year": 2019, "avg_price": 22000}}
  ]
}}
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", CHART_PICKER_PROMPT),
    ("human", "{question}")
])

chain = prompt | llm


def pick_chart(question: str, response) -> dict:
    if response['status'] == "error":
        return response

    answer = chain.invoke({
        "question": question,
        "sql": response['sql'],
        "data": response['data']
    })

    # If answer is AIMessage, get the text
    if hasattr(answer, "content"):
        answer_text = answer.content
    else:
        answer_text = answer

    # Remove markdown code block if present
    cleaned = re.sub(r"^```json\s*|\s*```$", "", answer_text.strip(), flags=re.MULTILINE)

    # Convert string to dict
    try:
        result = json.loads(cleaned)
    except json.JSONDecodeError:
        print("Could not parse JSON, returning raw string")
        result = cleaned

    return result

