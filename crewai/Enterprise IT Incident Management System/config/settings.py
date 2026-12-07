import os
from dotenv import load_dotenv
from crewai import LLM
load_dotenv()

OPENAI_ENDPOINT=os.getenv("OPENAI_ENDPOINT")
OPENAI_MODEL_NAME=os.getenv("OPENAI_MODEL_NAME")
OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")
OPENAI_API_VERSION=os.getenv("OPENAI_API_VERSION")


os.environ["OPENAI_ENDPOINT"]=OPENAI_ENDPOINT
os.environ["OPENAI_API_KEY"]=OPENAI_API_KEY
os.environ["OPENAI_API_VERSION"]=OPENAI_API_VERSION

llm=LLM(
    model="azure/{OPENAI_MODEL_NAME}",
    api_key="OPENAI_API_KEY",
    api_version="OPENAI_API_VERSION",
    endpoint="OPENAI_ENDPOINT"

)