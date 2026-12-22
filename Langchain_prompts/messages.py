from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from langchain_groq import ChatGroq

from dotenv import load_dotenv
import os
load_dotenv()

model=ChatGroq(model="openai/gpt-oss-20b", groq_api_key=os.environ.get('GROQ_API_KEY'))

messages=[
    SystemMessage(content="You are a helpful assistant."),
    HumanMessage(content="What is the capital of France?")
]

output=model.invoke(messages)

messages.append(AIMessage(content=output.content))
print(messages)