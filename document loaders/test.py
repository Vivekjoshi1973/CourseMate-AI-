from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter 
# character based splitting uses default "\n\n"
splitter=CharacterTextSplitter( # see sepearator and decide chunk size based on that 
    separator="", # important to split into  chunk 
    chunk_size=500,
    chunk_overlap=1

)

# when chunk size increases then it start splitting on the basis of spaces 

data=TextLoader("./document loaders/neural_networks_overview.txt")
docs=data.load()
# print(docs[0]) # to se very first document inside list 
# print(docs[0].page_content) # to see only page content 
# print(len(docs)) #print length

chunks=splitter.split_documents(docs)
print(len(chunks))


for i in chunks:
    print(i.page_content)
    # to show gap between chunks 
    print()
    print()
    print()




