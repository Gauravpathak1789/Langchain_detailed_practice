
# from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
# from dotenv import load_dotenv
# import os

# # Load .env
# load_dotenv()

# # Read API token
# HUGGINGFACEHUB_API_TOKEN = os.getenv("HUGGINGFACEHUB_API_TOKEN")

# if not HUGGINGFACEHUB_API_TOKEN:
#     raise ValueError("Hugging Face API token not found!")

# # Model
# repo_id = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"

# llm = HuggingFaceEndpoint(
#     repo_id=repo_id,
#     task="text-generation",
#     huggingfacehub_api_token=HUGGINGFACEHUB_API_TOKEN,
#     provider="auto"
# )

# model = ChatHuggingFace(llm=llm)

# response = model.invoke("What is the capital of Bihar?")

# print(response.content)
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

model = ChatOpenAI(
    model="prime-intellect/intellect-4:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0.7
)

response = model.invoke("What is the capital of Bihar?")
print(response.content)
