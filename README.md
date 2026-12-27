# Coursemate AI

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://coursemate-ai-app.streamlit.app/)

A RAG-powered document chat app. Upload a PDF, TXT or MD file and ask questions about it — answers come back with page-numbered sources.

**Live app: [coursemate-ai-app.streamlit.app](https://coursemate-ai-app.streamlit.app/)**

Built with **Streamlit**, **LangChain**, **Google Gemini** and **ChromaDB**.

## Features

- **Chat with your documents** — conversational answers with follow-up context
- **Multiple formats** — PDF, TXT, MD (no extra dependencies)
- **Real sources** — every answer shows the retrieved chunks with page numbers
- **In-memory index** — your document is processed per session, nothing persisted to disk
- **Dark UI** — black + acid-green theme inspired by [Watermelon UI](https://ui.watermelon.sh/)

## Architecture

```
Document ──▶ Loader ──▶ Text Splitter ──▶ Embeddings ──▶ Chroma (in-memory)
 (upload)   (pdf/txt)   (500 / 200)     (Gemini)            │
                                                             ▼
Answer ◀── Gemini 2.5 Flash ◀── Prompt + History ◀── Similarity Retriever (k=3)
```

| Component | Choice |
|-----------|--------|
| LLM | `gemini-2.5-flash` (temperature 0.3) |
| Embeddings | `models/gemini-embedding-001` |
| Vector store | ChromaDB (in-memory, per session) |
| Chunking | `RecursiveCharacterTextSplitter` — chunk 500, overlap 200 |
| Retrieval | similarity search, top 3 chunks |

## Project structure

```
.
├── app.py               # Streamlit UI
├── rag_pipeline.py      # RAG logic: load → chunk → embed → retrieve → answer
├── requirements.txt
├── .env                 # API keys (not committed)
└── final project/       # standalone copy of the app
```

## Setup

Prefer not to run locally? Skip to step 3 — the app is already live at **[coursemate-ai-app.streamlit.app](https://coursemate-ai-app.streamlit.app/)**.

**1. Install dependencies**

```bash
pip install -r requirements.txt
```

**2. Add your API key**

Create a `.env` file in the project root:

```
GOOGLE_API_KEY=your_key_here
```

Get a key at [Google AI Studio](https://aistudio.google.com/apikey).

**3. Run the app**

```bash
streamlit run app.py
```

Open the local URL shown in the terminal (default `http://localhost:8501`).

## How to use

1. Drop a **PDF / TXT / MD** file on the upload card
2. Click **Process document** — chunks are embedded and indexed
3. Ask questions in the chat box
4. Expand **Sources** under any answer to see the exact chunks and pages used
5. Use **Upload new document** to swap files, **New chat** to clear the conversation

## Project files (learning demos)

The repo ships only the files needed to run the app. Earlier learning demos (document loaders, retrievers, vector-store experiments, CLI `main.py`) live locally and were removed from the repository to keep it clean.

## License

MIT
