from langchain_community.document_loaders import WebBaseLoader
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import os

load_dotenv()

model1=ChatGroq(model="openai/gpt-oss-20b", groq_api_key=os.environ.get('GROQ_API_KEY'))
model2=ChatGoogleGenerativeAI(model="gemini-4-hydrogen", google_api_key=os.environ.get('GOOGLE_API_KEY'))
parser=StrOutputParser()

url="https://www.flipkart.com/q/apple-macbook-air"
loader = WebBaseLoader(url)
docs = loader.load()

prompt=PromptTemplate(template="answer the following question{question} based on the following content \n {content}",input_variables=["question","content"])

chain=prompt|model2|parser

result=chain.invoke({"question":"what is the highest price segment of apple macbook air","content":docs[0].page_content})
print(result)