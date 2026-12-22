from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()

model=ChatGroq(model="openai/gpt-oss-20b", groq_api_key=os.environ.get('GROQ_API_KEY'))

#1st prompt -> detailed report
template1=PromptTemplate(template="write a detailed report on the topic: {topic}", input_variables=["topic"])

#2nd prompt -> summary
template2=PromptTemplate(template="write a 5 line summary of the report: {report}", input_variables=["report"])

parser=StrOutputParser()

chain=template1|model|parser|template2|model|parser

result=chain.invoke({"topic":"Incarnation"})
print(result)