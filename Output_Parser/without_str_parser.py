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

prompt1=template1.invoke({"topic":"The impact of artificial intelligence on healthcare"})
result1=model.invoke(prompt1)

result2=model.invoke(template2.invoke({"report": prompt1}))
print(result2.content)



