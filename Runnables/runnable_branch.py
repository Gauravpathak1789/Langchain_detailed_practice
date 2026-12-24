from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough,RunnableBranch
from dotenv import load_dotenv
import os

load_dotenv()

model1=ChatGroq(model="openai/gpt-oss-20b", groq_api_key=os.environ.get('GROQ_API_KEY'))
model2=ChatGoogleGenerativeAI(model="gemini-4-hydrogen", google_api_key=os.environ.get('GOOGLE_API_KEY'))

parser=StrOutputParser()

prompt1=PromptTemplate(template="Write a detailed report on this topic \n {topic}",input_variables=["topic"])
prompt2=PromptTemplate(template="Write a summary of this report \n {report}",input_variables=["report"])
gen_report_chain=prompt1|model1|parser

branch_chain=RunnableBranch((lambda x: len(x.split())>260, prompt2|model2|parser),RunnablePassthrough())

chain=gen_report_chain|branch_chain
result=chain.invoke({"topic":"russia ukraine war"})
print(result)
chain.get_graph().print_ascii()