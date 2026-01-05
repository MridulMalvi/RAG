from langchain.text_splitter import CharacterTextSplitter
text=""
splitter = CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
    separator=''
)

result =splitter.split_text(text)
print(result)