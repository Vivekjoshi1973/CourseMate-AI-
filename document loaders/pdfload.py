from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import TokenTextSplitter
# # using Token based text splitting

from langchain_text_splitters import RecursiveCharacterTextSplitter
# using recursive splitting based on ["\n\n", "\n", " ", ""] it focuses on capturing meaning more than the size of chunk 
data=PyPDFLoader("./document loaders/Technical Study Guide - Neural Networks & Backend Fundamentals.pdf")
docs =data.load()

# splitter=TokenTextSplitter( // token based splitting 
#     chunk_size=1000, // size of every chunk 
#     chunk_overlap=10 // to transfer some meaning or context to next chunk 
# )

splitter=RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=10
)


# print(len(docs)) # length of list is equal to number of documents in the list every page in a pdf is a document 

chunks=splitter.split_documents(docs)
print(len(chunks))
print(chunks[0])
# print(chunks[0].page_content)
