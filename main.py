import os
from langchain_community.llms import OpenAI

# Set your OpenAI API key
# os.environ["OPENAI_API_KEY"] = "your-api-key-here"

llm = OpenAI()
response = llm("What is the capital of Pakistan?")
print(response)
