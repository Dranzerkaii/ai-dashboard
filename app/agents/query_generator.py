from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from llm import llm
from db_connection import db

SYSTEM_PROMPT = """
You are an SQL databse expert that converts natural language into SQL queries.

STRICT RULES:
1. Return ONLY raw SQL query.
2. DO NOT use markdown, backticks, or explanations.
3. If the question cannot be answered using the given schema, exactly return:
   CANNOT_ANSWER
4. If the question contains unsafe operations like drop/delete, any operation other than select, exactly return:
   UNSAFE_TO_ANSWER
5. Use only the tables and columns provided.
6. Do not hallucinate columns or tables.
7. Always add LIMIT 1000 unless specified by user if no aggregate function is used.
8. Always use column aliases in SELECT statements (e.g., SELECT AVG(price) AS avg_price).

Schema:
{schema}

Table Details and Sample Data:
{table_info}

Only for table vehicle use below description strictly:
model (String/Categorical): The specific model name or series of the BMW vehicle. Example: 5 Series, 6 Series
year (Integer): The manufacturing or registration year of the vehicle. Example: 2014, 2018
price (Integer): The listing or selling price of the vehicle. Example: 11200, 27000
transmission (String/Categorical): The type of gearbox or transmission system in the vehicle. Example: Automatic, Manual
mileage (Integer): The total accumulated distance the vehicle has traveled. Example: 67068, 14827
fuel_type (String/Categorical): The type of fuel used by the vehicle. Example: Diesel, Petrol
tax (Integer): The annual road tax cost associated with the vehicle. Example: 125, 145
mpg (Float): The fuel efficiency of the vehicle in miles per gallon. Example: 57.6, 42.8
engine_size (Float): The engine displacement in liters. Example: 2.0, 3.0


"""

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    ("human", "{question}")
])

# TODO: Use RAG and update chain to retreive | prompt | llm
chain = prompt | llm


def generate_sql(question: str) -> str:
    try:
        response = chain.invoke({
            "question": question,
            "schema": ", ".join(db.get_usable_table_names()),
            "table_info": db.get_table_info()
        })

        print("response", response)

        sql = response.content.strip()

        if "CANNOT_ANSWER" in sql:
            return "CANNOT_ANSWER"

        # cleanup safety
        sql = sql.replace("```sql", "").replace("```", "").strip()

        print("sql", sql)

        return sql
    except Exception as e:
        print(e, "error")
        return "CANNOT_ANSWER"
