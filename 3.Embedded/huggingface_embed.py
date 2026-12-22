from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
import os
load_dotenv()

embeddings = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')
# result = embeddings.embed_query("What is the capital of Bihar?")
documents=["Ashoka was a great emperor of India","Ramanujan was a great mathematician of India","Adi Guru Shankracharya was a great philosopher of India"]
result = embeddings.embed_documents(documents)
print(str(result))