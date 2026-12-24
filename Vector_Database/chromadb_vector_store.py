from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from dotenv import load_dotenv
import os
load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(model='gemini-embedding-2')

#create a langchin documnets for IPL players

doc1=Document(page_content="Virat Kohli is an Indian cricketer and former captain of the Indian national team. He is widely regarded as one of the best batsmen in the world and has numerous records to his name.", metadata={"player": "Virat Kohli", "team": "Royal Challengers Bangalore"})
doc2=Document(page_content="MS Dhoni is a former Indian cricketer and captain of the Indian national team. He is known for his calm demeanor and exceptional wicket-keeping skills. Dhoni led India to victory in the 2007 ICC World Twenty20 and the 2011 ICC Cricket World Cup.", metadata={"team": "Chennai Super Kings"})
doc3=Document(page_content="Rashid Khan is an Afghan cricketer who plays for the Afghanistan national team and various T20 leagues around the world. He is known for his leg-spin bowling and has been a key player for the Sunrisers Hyderabad in the Indian Premier League.", metadata={"team": "Sunrisers Hyderabad"})
doc4=Document(page_content="Ben Stokes is an English cricketer who plays for the England national team and various T20 leagues. He is an all-rounder known for his aggressive batting and effective bowling. Stokes has been a crucial player for the Rajasthan Royals in the Indian Premier League.", metadata={"team": "Rajasthan Royals"})
doc5=Document(page_content="Andre Russell is a West Indian cricketer who plays for the West Indies national team and various T20 leagues. He is known for his explosive batting and fast bowling. Russell has been a key player for the Kolkata Knight Riders in the Indian Premier League.", metadata={"team": "Kolkata Knight Riders"})
docs=[doc1,doc2,doc3,doc4,doc5]

vector_store=Chroma(embedding_function=embeddings,collection_name="ipl_players",persist_directory="ipl_chroma_db_")


# #add documents to the vector store
vector_store.add_documents(docs)

#view the documents in the vector store
retrieved_docs=vector_store.get()
print(retrieved_docs)

#search documents in the vector store
query="Who is the player who can bat and bowl effectively?"
result=vector_store.similarity_search(query,k=1)
print(result[0].page_content)

#update a document in the vector store
updated_doc1=Document(page_content="Viart Kohli is the former captain of RCB and one of the best batsmen in the world.",metadata={"team":"Royal Challengers Bangalore"})
vector_store.update_document(document_id='a99fedcc-8899-49f5-b797-71094a54bbbe',document=updated_doc1)

#delete a document from the vector store
vector_store.delete(ids='344995e9-f3a7-49e4-89f5-5fc831e2506b')

#view the documents in the vector store after update and delete
retrieved_docs=vector_store.get(include=['embeddings','documents','metadatas'])
print(retrieved_docs)