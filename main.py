
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import TextLoader 
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter



load_dotenv()

# data=TextLoader("./document loaders/neural_networks_overview.txt") # loading data using text loader ( loading a .txt file)
data=PyPDFLoader("./document loaders/Technical Study Guide - Neural Networks & Backend Fundamentals.pdf")  # loading a .pdf file using pypdfloader 
docs=data.load() # making a object of our file

# defining how chunking is working 
splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=200
)

chunks=splitter.split_documents(docs);
template=ChatPromptTemplate.from_messages(
    [("system","you are a AI that summarizes the text"),
     ("human","{data}")] # human is sending text to system to summarize the text 
)

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3
)

prompt = template.format_messages(data=docs[0].page_content) # fetching pagecontent from file and giving it to chat prompt tempalte 
# we are only semding a part of pdf one document only due the size of context window it means we cant send a lot of data at once 

result = model.invoke(prompt)

print(result.content)

# if rate limiting exceeded shows then we need to implement chunking first then store it in vector db then give it to the llm 
# every model has a different context window 

# we cant make database here because we have to run this file again and again and database will be created again and again 
# so create a new file and make db there 
