# rag pipeline for coursemate ai
# handles: pdf -> chunks -> embeddings -> chroma -> retrieve -> gemini answer
import os
import tempfile

from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_community.vectorstores import Chroma
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

SYSTEM_PROMPT = """You are Coursemate AI, a helpful study assistant.
Answer the user's question using ONLY the context from their uploaded document.
If the answer is not in the context, say you could not find it in the document.
Be concise and cite page numbers when possible.

Context:
{context}"""


def process_document(uploaded_file, on_status=None):
    # save upload to a temp file because loaders need a path
    def notify(msg):
        if on_status:
            on_status(msg)

    notify("Reading document...")
    suffix = os.path.splitext(uploaded_file.name)[1].lower() or ".pdf"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(uploaded_file.getvalue())
        tmp_path = tmp.name

    try:
        if suffix == ".pdf":
            loader = PyPDFLoader(tmp_path)
        else:
            # .txt, .md and other plain-text formats
            loader = TextLoader(tmp_path, encoding="utf-8")
        docs = loader.load()

        notify("Splitting into chunks...")
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=200,
        )
        chunks = splitter.split_documents(docs)

        notify("Creating embeddings...")
        embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

        notify("Indexing in vector store...")
        # in-memory chroma: no persist_directory, lives only for this session
        vectorstore = Chroma.from_documents(
            documents=chunks,
            embedding=embeddings,
        )
    finally:
        os.unlink(tmp_path)

    notify(f"Done - {len(chunks)} chunks from {len(docs)} pages")
    return vectorstore, len(chunks), len(docs)


def answer_query(vectorstore, history, query):
    # retrieve top 3 similar chunks
    retriever = vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 3},
    )
    source_chunks = retriever.invoke(query)

    context = "\n\n".join(
        f"[Page {c.metadata.get('page', 0) + 1}]\n{c.page_content}"
        for c in source_chunks
    )

    # rebuild conversation so follow-up questions keep context
    messages = [SystemMessage(content=SYSTEM_PROMPT.format(context=context))]
    for msg in history:
        if msg["role"] == "user":
            messages.append(HumanMessage(content=msg["content"]))
        else:
            messages.append(AIMessage(content=msg["content"]))
    messages.append(HumanMessage(content=query))

    model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)
    result = model.invoke(messages)

    # gemini can return content as a list of blocks (with signature metadata)
    raw = result.content
    if isinstance(raw, list):
        answer = "".join(
            block.get("text", "") if isinstance(block, dict) else str(block)
            for block in raw
        )
    else:
        answer = raw

    sources = [
        {
            "page": c.metadata.get("page", 0) + 1,
            "text": c.page_content,
        }
        for c in source_chunks
    ]
    return answer, sources
