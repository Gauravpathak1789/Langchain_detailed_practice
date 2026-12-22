#MessagesPlaceholder is an empty slot in a chat prompt that gets filled with a list of past messages at runtime. It gives the chatbot memory of earlier conversation, so it can answer follow-ups like "Where is my refund?" in context
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from dotenv import load_dotenv
import os
load_dotenv()

model=ChatGroq(model="openai/gpt-oss-20b", groq_api_key=os.environ.get('GROQ_API_KEY'))

# chat template
chat_template=ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant."),
    MessagesPlaceholder(variable_name="chat_history"),
    ("user", "{input}")
])

chat_history=[]
# load history
with open("C:\\Users\\Hp\\OneDrive\\Desktop\\Langchain\\Langchain_prompts\\chat_hsitory.txt") as f:
    chat_history.extend(f.readlines())

# print("Chat history loaded:", chat_history)

chain=chat_template|model
# carete prompt
prompt=chain.invoke({"chat_history": chat_history, "input": "Where is my refund?"})

print("Prompt created:", prompt.content)