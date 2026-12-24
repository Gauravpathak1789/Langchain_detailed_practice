from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence
from dotenv import load_dotenv
import os

load_dotenv()

model1=ChatGroq(model="openai/gpt-oss-20b", groq_api_key=os.environ.get('GROQ_API_KEY'))
model2=ChatGoogleGenerativeAI(model="gemini-4-hydrogen", google_api_key=os.environ.get('GOOGLE_API_KEY'))

parser=StrOutputParser()

prompt1=PromptTemplate(template="Write a joke on this topic \n {topic}",input_variables=["topic"])
prompt2=PromptTemplate(template="Explain the following joke  \n {joke}",input_variables=["joke"])

chain=RunnableSequence(prompt1,model1,parser,prompt2,model1,parser)
result=chain.invoke({"topic":"Artificial Intelligence"})
print(result)