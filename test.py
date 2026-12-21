from app.db import init
from app.services.llm import respond

output = respond("You are a helpful assistant.", "What is RAG?")
print("Response:", output)