from langchain_community.document_loaders import TextLoader
from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableSequence ,RunnableParallel

import os

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen3-Coder-480B-A35B-Instruct-FP8",
    task="text-generation",
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN")

                )
model = ChatHuggingFace(llm=llm)

loader = TextLoader("example.txt")

docs = loader.load()
# print(docs[0].metadata)

parser =StrOutputParser()

prompt =PromptTemplate(template="GIve summary of the text {text}",
                         input_variables=["text"]
                         )

chain = prompt |model |parser

print(chain.invoke({"text":docs[0].page_content}))