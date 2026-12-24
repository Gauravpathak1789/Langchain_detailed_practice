from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(r'C:\Users\Hp\OneDrive\Desktop\Langchain\Document_Loaders\DARKWEB.pdf')

docs = loader.load()

print(len(docs))

print(docs[0].page_content)
print(docs[1].metadata)