from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langserve import add_routes
from langchain_community.llms import Ollama

app = FastAPI(
    title="LangChain Server (Ollama)",
    version="1.0",
    description="Local GenAI API using Ollama"
)

# Ollama model (make sure ollama is running)
llm = Ollama(model="llama2")

# Prompts
prompt1 = ChatPromptTemplate.from_template("Write a poem about {topic}")
prompt2 = ChatPromptTemplate.from_template("Write an essay about {topic}")

# Routes
add_routes(app, prompt1 | llm, path="/poem")
add_routes(app, prompt2 | llm, path="/essay")


