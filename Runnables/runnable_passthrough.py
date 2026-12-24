from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough,RunnableParallel
from dotenv import load_dotenv
import os

load_dotenv()

model1=ChatGroq(model="openai/gpt-oss-20b", groq_api_key=os.environ.get('GROQ_API_KEY'))
model2=ChatGoogleGenerativeAI(model="gemini-4-hydrogen", google_api_key=os.environ.get('GOOGLE_API_KEY'))

parser=StrOutputParser()

prompt1=PromptTemplate(template="Write a joke about \n {topic}",input_variables=["topic"])
prompt2=PromptTemplate(template="Explain the following joke: \n {joke}",input_variables=["joke"])
 

joke_gen_chain=prompt1|model1|parser

parallel_chain=RunnableParallel({
     "joke":RunnablePassthrough(),
     "explanation": prompt2|model2|parser
 })

final_chain=joke_gen_chain|parallel_chain
result=final_chain.invoke({"topic":"Cricket"})
print(result)