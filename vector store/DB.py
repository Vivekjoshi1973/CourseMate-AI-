from langchain_community.vectorstores import Chroma  # importing chroma db 
from langchain_google_genai import GoogleGenerativeAIEmbeddings # for embeddings 
from dotenv import load_dotenv # lead .env file to use the api key 

load_dotenv()

from langchain_core.documents import Document # using this we can create our own document 

# instead of giving the whole pdf and creating its chunks we are creating documents by ourself and giving it
docs = [
    Document(page_content="Python is widely used in Artificial Intelligence.", metadata={"source": "AI_book"}),
    Document(page_content="Pandas is used for data analysis in Python.", metadata={"source": "DataScience_book"}),
    Document(page_content="Neural networks are used in deep learning.", metadata={"source": "DL_book"}),
]

# now generating embeddings of the document , chroma db generates embeddings by itself but we have to tell it through which we are generating the embeddings


embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001") # from langchain docs ,  telling through which model we are genarating embeddings 
# creating vector store and telling our vector store to take document and use the embedding model and where to store them we will specify that in it 
 
vectorstore=Chroma.from_documents(
    documents =docs,
    embedding=embeddings,
    persist_directory="chroma-db" # creating a local storage to save our data 
)

# now our vector store will be created (as many times run code) 
# if we run our program at the moment a new folder name chroma-db will be created  a basic sqllite3 file will be created that is a basic database 
# all the embeddings has been created and stored inside the files in the chroma db with structure so that we can search it in a fast way 

# now after storing info in chroma db we obviously will search or we can say retrieve info also and for that we use something called retrievers 
# vector stores are not responsible for answering your questions they are important for retrieving your info .
# LLM is responsible for answering our questions 
# but LLM dont know about our documents 
# vector store on the basis of our question find some similar things in the documents and retrieve it and give it to llm and llm then answers the question 
result=vectorstore.similarity_search("what is use for data analysis?",k=2)
# k stands for no of similar results we want 
for r in result:
    print(r)
    print(r.page_content)
    print(r.metadata)

# what will happen it will create three embeddings again in the db so it will give result two times 
# although we can delete chroma db folder and then rerun program it will create folder and give single response then  

retriever=vectorstore.as_retriever()
docs=retriever.invoke("Explore deep learning ")

for d in docs:
    print(d.page_content)