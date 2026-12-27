# in this file we gonna 
# load pdf, split into chunks, create the embeddings , store into chroma 
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

# loading data 
load_dotenv()
data =PyPDFLoader("./document loaders/Technical Study Guide - Neural Networks & Backend Fundamentals.pdf")
docs=data.load()

# splitting data into chunks 
splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=200
)

# using splitter
chunks=splitter.split_documents(docs)
embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

vectorstore=Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="chroma_db"

)

# as we run this file it will create chunks then embeddings then store them in vector db 
# but benefit is that once the database is made then we dont need to run this file  again 
# becoz after that we use the db that is created to retrieve the data from it 



