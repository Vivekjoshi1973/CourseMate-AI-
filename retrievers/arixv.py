import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
# using axirv a external resource to search for the data that we want (by data source method )
from langchain_community.retrievers import ArxivRetriever

#create the retriever
retriever=ArxivRetriever(
    load_max_docs=2, # number of papers to retrieve 
    load_all_available_meta=True
)

# query axriv
docs=retriever.invoke("large language models")

# print results
for i , doc in enumerate(docs):
    print(f"Result {i+1}")
    print("Title: ", doc.metadata.get("Title"))
    print("Authors: ", doc.metadata.get("Authors"))
    print("Summary: ", doc.page_content[:500]) # print first 500 characters 

# we will get the 2 most relevant research paper each contain 500 character each on our topic from axirv database 