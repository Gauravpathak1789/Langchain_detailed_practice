from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnableLambda,RunnablePassthrough
from dotenv import load_dotenv
import os

load_dotenv()

model1=ChatGroq(model="openai/gpt-oss-20b", groq_api_key=os.environ.get('GROQ_API_KEY'))
model2=ChatGoogleGenerativeAI(model="gemini-4-hydrogen", google_api_key=os.environ.get('GOOGLE_API_KEY'))

parser=StrOutputParser()

def word_count(text):
    return len(text.split())


prompt1=PromptTemplate(template="Write a joke about \n {topic}",input_variables=["topic"])

joke_gen_chain=prompt1|model1|parser

parallel_chain=RunnableParallel({
     "joke":RunnablePassthrough(),
        "word_count":RunnableLambda(word_count)
})

final_chain=joke_gen_chain|parallel_chain
result=final_chain.invoke({"topic":"Cricket"})
print(result)