from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

model=ChatGroq(model="openai/gpt-oss-20b", groq_api_key=os.environ.get('GROQ_API_KEY'))

parser=StrOutputParser()

prompt=PromptTemplate(template="Generate 5 interesting facts about thistopic: {topic}", input_variables=["topic"])

chain=prompt|model|parser
result=chain.invoke({"topic":"The ten mahavidyas"})
print(result)
print(chain.get_graph().draw_mermaid())