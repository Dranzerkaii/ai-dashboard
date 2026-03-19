

from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

# Load variables from .env file into os.environ
load_dotenv()

# Access variables using os.getenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY") 

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    # model="gemini-3.1-pro-preview",
    api_key=GOOGLE_API_KEY,
    temperature=0.1,  # Gemini 3.0+ defaults to 1.0
    max_tokens=None,
    timeout=None,
    max_retries=2
)