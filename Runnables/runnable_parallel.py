from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
from dotenv import load_dotenv
import os

load_dotenv()

model1=ChatGroq(model="openai/gpt-oss-20b", groq_api_key=os.environ.get('GROQ_API_KEY'))
model2=ChatGoogleGenerativeAI(model="gemini-4-hydrogen", google_api_key=os.environ.get('GOOGLE_API_KEY'))

parser=StrOutputParser()

prompt1=PromptTemplate(template="Generate a tweet about \n {topic}",input_variables=["topic"])
prompt2=PromptTemplate(template="Generate a LinkedIn post about \n {topic}",input_variables=["topic"])


parallel_chain=RunnableParallel({
    "tweet": prompt1|model1|parser,
    "linkedin": prompt2|model2|parser
})

result=parallel_chain.invoke({"topic":"Artificial Intelligence"})
print(result)