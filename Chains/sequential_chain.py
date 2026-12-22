from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

model=ChatGroq(model="openai/gpt-oss-20b", groq_api_key=os.environ.get('GROQ_API_KEY'))

parser=StrOutputParser()

prompt1=PromptTemplate(template="Write a detailed report on this topic:{topic}",input_variables=["topic"])
prompt2=PromptTemplate(template="Write a 5 line summary of the report:{report}",input_variables=["report"])

chain=prompt1|model|parser|prompt2|model|parser
result=chain.invoke({"topic":"Incarnation"})
print(result)
chain.get_graph().print_ascii()