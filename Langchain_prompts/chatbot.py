#this is the static multi turn chat conversation  using sytem, human and ai messages with the model using the langchain_core.messages module
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from dotenv import load_dotenv
import os
load_dotenv()

model=ChatGroq(model="openai/gpt-oss-20b", groq_api_key=os.environ.get('GROQ_API_KEY'))

chat_history=[SystemMessage(content="You are a helpful AI assistant.")]

while True:
    user_input=input("User: ")
    chat_history.append(HumanMessage(content=user_input))
    if user_input.lower() == "exit":
        break
    output=model.invoke(chat_history)
    chat_history.append(AIMessage(content=output.content))
    print("AI:", output.content)

print("Chat session ended.", "Final chat history:")
for message in chat_history:
    print(message)