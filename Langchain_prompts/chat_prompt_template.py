
#this is for the dynamic  multi turn chat conversation with the model using the chat prompt template
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os
load_dotenv()


model=ChatGroq(model="openai/gpt-oss-20b", groq_api_key=os.environ.get('GROQ_API_KEY'))

chat_prompt=ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{question}")
])

chain=chat_prompt|model

output=chain.invoke({"question": "Write a poem about the moon in the style of adi guru shankracharya."})
print(output.content)