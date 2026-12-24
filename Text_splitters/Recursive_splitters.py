from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(r'C:\Users\Hp\OneDrive\Desktop\Langchain\Document_Loaders\DARKWEB.pdf')
docs = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=0)

splitter=text_splitter.split_documents(docs)
print(len(splitter))
print(splitter[0].page_content)