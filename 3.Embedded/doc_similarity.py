from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


embeddings = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')
documents = [
    "Virat Kohli is an Indian cricketer known for his aggressive batting and leadership.",
    "MS Dhoni is a former Indian captain famous for his calm demeanor and finishing skills.",
    "Sachin Tendulkar, also known as the 'God of Cricket', holds many batting records.",
    "Rohit Sharma is known for his elegant batting and record-breaking double centuries.",
    "Jasprit Bumrah is an Indian fast bowler known for his unorthodox action and yorkers."
]

query = "Who is the best bowler in the Indian Cricket?"

query_embedding = embeddings.embed_query(query)
document_embeddings = embeddings.embed_documents(documents)

similarities = cosine_similarity([query_embedding], document_embeddings)
most_similar_index = np.argmax(similarities)    
print(f"The most similar document is at index {most_similar_index}: {documents[most_similar_index]}")