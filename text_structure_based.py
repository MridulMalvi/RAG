from langchain.text_splitter import RecursiveCharacterTextSplitter
text =" "

splitter =RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap =0)
      
chunks =splitter.split_text(text)
print(chunks)