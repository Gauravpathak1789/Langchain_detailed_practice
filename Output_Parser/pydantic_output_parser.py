from langchain_groq import ChatGroq
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from pydantic import Field, BaseModel
import os
load_dotenv()

model=ChatGroq(model="openai/gpt-oss-20b", groq_api_key=os.environ.get('GROQ_API_KEY'))


class Person(BaseModel):
    name: str = Field(..., description="The name of the person")
    age: int = Field(gt=18, description="The age of the person")
    city: str = Field(..., description="The city of the person")

parser=PydanticOutputParser(pydantic_object=Person)

template=PromptTemplate(template="Give me the name,age and city of a frictional {place} person \n {format_instruction}",input_variables=["place"],partial_variables={"format_instruction":parser.get_format_instructions()})


chain=template|model|parser
result=chain.invoke({"place":"Indian"})
print(result)