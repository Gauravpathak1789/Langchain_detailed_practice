from langchain_community.document_loaders import CSVLoader
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

model1=ChatGroq(model="openai/gpt-oss-20b", groq_api_key=os.environ.get('GROQ_API_KEY'))
model2=ChatGoogleGenerativeAI(model="gemini-4-hydrogen", google_api_key=os.environ.get('GOOGLE_API_KEY'))
parser=StrOutputParser()

loader=CSVLoader(file_path=r"C:\Users\Hp\OneDrive\Desktop\Langchain\Document_Loaders\Social_Network_Ads.csv")
docs=loader.load()
print(len(docs))
print(docs[0].page_content)