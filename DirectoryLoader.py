from langchain_community.document_loaders import DirectoryLoader ,PyPDFLoader

loader = DirectoryLoader(
    path="dir_name",
    glob="*.pdf", #type
    loader_cls=PyPDFLoader
)

docs =loader.load()
# docs =loader.lazy_load() #for too many file to load at same time


print(docs[0].page_content)
print(docs[0].metadata)