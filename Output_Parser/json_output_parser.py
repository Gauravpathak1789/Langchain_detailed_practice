from langchain_groq import ChatGroq
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()

model=ChatGroq(model="openai/gpt-oss-20b", groq_api_key=os.environ.get('GROQ_API_KEY'))
parser=JsonOutputParser()

template=PromptTemplate(template="Give me the name,age and country of a frictional person \n {format_instruction}",input_variables=[],partial_variables={"format_instruction":parser.get_format_instructions()})

# prompt=template.format()
# result=model.invoke(prompt)
# print(parser.parse(result.content))

chain=template|model|parser
result=chain.invoke({})
print(result) 