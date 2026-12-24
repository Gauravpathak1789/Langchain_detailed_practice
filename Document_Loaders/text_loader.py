from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import TextLoader
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

model1=ChatGroq(model="openai/gpt-oss-20b", groq_api_key=os.environ.get('GROQ_API_KEY'))
model2=ChatGoogleGenerativeAI(model="gemini-4-hydrogen", google_api_key=os.environ.get('GOOGLE_API_KEY'))
parser=StrOutputParser()

loader=TextLoader(file_path="C:\\Users\\Hp\\OneDrive\\Desktop\\Langchain\\Document_Loaders\\cricket.txt",encoding='utf-8')
docs=loader.load()
# print(docs[0].page_content)
# print(docs[0].metadata)
prompt=PromptTemplate(template="Write a summary of the following poem \n {poem}",input_variables=["poem"])

chain=prompt|model1|parser

result=chain.invoke({"poem":docs[0].page_content})
print(result)