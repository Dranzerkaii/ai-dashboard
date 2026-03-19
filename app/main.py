from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agents.query_generator import generate_sql
from agents.query_runner import execute_sql
from agents.chart_picker import pick_chart
import json

app = FastAPI()

# Allow CORS so React frontend can call API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # frontend origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define the expected request body
class QueryRequest(BaseModel):
    question: str

@app.post("/api/query")
def chat(request: QueryRequest):
    # Get the question from frontend
    question = request.question
    
    # Generate SQL from question
    sql = generate_sql(question)

    # Execute SQL and get result
    response = execute_sql(sql)
    print("SQL Response:", response)

    # Pick chart type based on question, sql & result
    chart_result = pick_chart(question, response)
    print("Chart Result:", chart_result)
    print(type(chart_result), "chart_result")
    print(type(chart_result),"chart_result")

    # Send back chart type , confidence, and data to frontend
    return chart_result
