from langchain_community.document_loaders import PyPDFLoader

loder = PyPDFLoader("FILE_name")
docs=loader.load() #DIVIDE Document by pages

print(docs)