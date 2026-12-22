from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os
load_dotenv()

model=ChatGoogleGenerativeAI(model="gemini-3.7-flash", google_api_key=os.environ.get('GOOGLE_API_KEY'))
output=model.invoke("Write a poem about the moon in the style of adi guru shankracharya.")
print(output.content.text)

