from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.runnables import RunnableParallel,RunnableBranch,RunnableLambda
from dotenv import load_dotenv
import os
from pydantic import BaseModel, Field
from typing import Literal

load_dotenv()

class SentimentClassification(BaseModel):
    sentiment: Literal["positive", "negative", "neutral"] = Field(..., description="Give the sentiment of the feedback.")

parser1=PydanticOutputParser(pydantic_object=SentimentClassification)

model1=ChatGroq(model="openai/gpt-oss-20b", groq_api_key=os.environ.get('GROQ_API_KEY'))
model2=ChatGoogleGenerativeAI(model="gemini-4-hydrogen", google_api_key=os.environ.get('GOOGLE_API_KEY'))

parser=StrOutputParser()

prompt1=PromptTemplate(template="Classify the following sentiments into positive, negative, or neutral \n {feedback} \n {format_instruction}",input_variables=["feedback"], partial_variables={"format_instruction": parser1.get_format_instructions()})

prompt2=PromptTemplate(template=    "The customer's feedback was {sentiment}. Write a short thank-you reply. \n {sentiment}",input_variables=["sentiment"])

prompt3=PromptTemplate(template=    "The customer's feedback was {sentiment}. Write a short apology reply. \n {sentiment}",input_variables=["sentiment"])

classifier_chain=prompt1|model1|parser1

conditional_chain=RunnableBranch(
    (lambda x:x.sentiment=='positive',prompt2|model2|parser),
    (lambda x:x.sentiment=='negative',prompt3|model2|parser),
    RunnableLambda(lambda x: "The feedback is neutral, no response needed.")
)

chain=classifier_chain|conditional_chain

result=chain.invoke({"feedback":"The product is very terrible and I am not satisfied with it."})
print(result)
chain.get_graph().print_ascii()