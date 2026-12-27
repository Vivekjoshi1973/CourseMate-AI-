import html

import streamlit as st
from dotenv import load_dotenv

from rag_pipeline import answer_query, process_document

load_dotenv()

st.set_page_config(
    page_title="Coursemate AI",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------- watermelon ui inspired css ----------------
st.markdown(
    """
<style>
    /* ---- base ---- */
    .stApp {
        background-color: #0a0a0a;
        color: #ededed;
    }
    .stApp header[data-testid="stHeader"] { display: none; }
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }

    .block-container {
        padding-top: 2rem;
        max-width: 1100px;
    }

    /* ---- sidebar ---- */
    [data-testid="stSidebar"] {
        background-color: rgba(14, 14, 14, 0.85);
        backdrop-filter: blur(14px);
        border-right: 1px solid #1f1f1f;
    }
    [data-testid="stSidebar"] .block-container { padding-top: 2rem; }

    .cm-side-title {
        font-family: "Inter", sans-serif;
        font-weight: 800;
        font-size: 1.4rem;
        letter-spacing: -0.02em;
        color: #f5f5f5;
        margin-bottom: 0.1rem;
    }
    .cm-side-title span {
        font-family: "JetBrains Mono", monospace;
        color: #c8ff00;
        font-weight: 400;
    }
    .cm-side-sub {
        font-family: "JetBrains Mono", monospace;
        font-size: 0.72rem;
        color: #6b6b6b;
        text-transform: uppercase;
        letter-spacing: 0.18em;
        margin-bottom: 1.4rem;
    }

    /* ---- uploader ---- */
    [data-testid="stFileUploader"] {
        background: #121212;
        border: 1px dashed #2e2e2e;
        border-radius: 14px;
        padding: 0.4rem;
    }
    [data-testid="stFileUploader"]:hover {
        border-color: #c8ff00;
    }
    [data-testid="stFileUploaderDropzone"] {
        background: transparent !important;
        border: none !important;
    }
    [data-testid="stFileUploader"] span {
        color: #c8ff00;
    }

    /* ---- buttons ---- */
    .stButton > button {
        background-color: #c8ff00;
        color: #0a0a0a;
        border: none;
        border-radius: 10px;
        font-weight: 700;
        font-family: "JetBrains Mono", monospace;
        letter-spacing: 0.03em;
        transition: transform 0.12s ease, box-shadow 0.12s ease;
    }
    .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 0 22px rgba(200, 255, 0, 0.35);
        border: none;
        color: #0a0a0a;
    }
    .stButton > button:disabled {
        background-color: #1a1a1a;
        color: #555;
        box-shadow: none;
    }

    /* ---- hero ---- */
    .cm-hero {
        text-align: center;
        padding-top: 7vh;
    }
    .cm-hero-tag {
        display: inline-block;
        font-family: "JetBrains Mono", monospace;
        font-size: 0.7rem;
        text-transform: uppercase;
        letter-spacing: 0.3em;
        color: #c8ff00;
        background: rgba(200, 255, 0, 0.07);
        border: 1px solid rgba(200, 255, 0, 0.25);
        border-radius: 999px;
        padding: 0.4rem 1.1rem;
        margin-bottom: 1.6rem;
    }
    .cm-hero h1 {
        font-family: "Inter", sans-serif;
        font-weight: 800;
        font-size: 3.8rem;
        letter-spacing: -0.04em;
        color: #f5f5f5;
        line-height: 1.05;
        margin: 0;
    }
    .cm-hero h1 span {
        font-family: "JetBrains Mono", monospace;
        font-weight: 400;
        color: #c8ff00;
    }
    .cm-hero p {
        font-size: 1.05rem;
        color: #8a8a8a;
        margin-top: 1rem;
    }
    .cm-hero-mono {
        font-family: "JetBrains Mono", monospace;
        font-size: 0.78rem;
        color: #4d4d4d;
        margin-top: 2.2rem;
        letter-spacing: 0.05em;
    }
    .cm-hero-mono b { color: #c8ff00; font-weight: 400; }

    /* ---- chat ---- */
    [data-testid="stChatMessage"] {
        background: transparent;
        border: none;
        padding: 0.4rem 0;
    }
    .cm-bubble {
        border-radius: 16px;
        padding: 1rem 1.25rem;
        line-height: 1.6;
        font-size: 0.97rem;
        max-width: 85%;
    }
    .cm-bubble-user {
        background: #c8ff00;
        color: #0a0a0a;
        font-weight: 500;
        margin-left: auto;
        border-bottom-right-radius: 4px;
    }
    .cm-bubble-bot {
        background: #141414;
        color: #ededed;
        border: 1px solid #1f1f1f;
        border-left: 3px solid #c8ff00;
        border-bottom-left-radius: 4px;
    }
    .cm-row {
        display: flex;
        margin-bottom: 0.4rem;
    }
    .cm-row-user { justify-content: flex-end; }
    .cm-row-bot { justify-content: flex-start; }

    /* ---- sources ---- */
    [data-testid="stExpander"] {
        background: #121212;
        border: 1px solid #1f1f1f;
        border-radius: 12px;
        margin-top: 0.5rem;
        overflow: hidden;
    }
    [data-testid="stExpander"] summary {
        font-family: "JetBrains Mono", monospace;
        font-size: 0.75rem;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        color: #c8ff00;
    }
    .cm-source {
        font-family: "JetBrains Mono", monospace;
        font-size: 0.78rem;
        color: #9a9a9a;
        background: #0d0d0d;
        border-left: 2px solid #c8ff00;
        border-radius: 6px;
        padding: 0.7rem 0.9rem;
        margin: 0.4rem 0;
        white-space: pre-wrap;
        word-break: break-word;
    }
    .cm-source b { color: #c8ff00; font-weight: 400; }

    /* ---- status pill ---- */
    .cm-status {
        font-family: "JetBrains Mono", monospace;
        font-size: 0.72rem;
        color: #6b6b6b;
        background: #121212;
        border: 1px solid #1f1f1f;
        border-radius: 10px;
        padding: 0.55rem 0.8rem;
        margin-top: 0.6rem;
    }
    .cm-status b { color: #c8ff00; font-weight: 400; }

    /* ---- chat input ---- */
    [data-testid="stChatInput"] {
        background: #121212;
        border: 1px solid #1f1f1f;
        border-radius: 14px;
    }
    [data-testid="stChatInput"] textarea {
        color: #ededed;
    }

    /* ---- upload card (main page) ---- */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: #121212;
        border-color: #1f1f1f;
        border-radius: 18px;
        box-shadow: 0 0 60px rgba(200, 255, 0, 0.04);
    }
    .cm-upload-label {
        font-family: "JetBrains Mono", monospace;
        font-size: 0.7rem;
        text-transform: uppercase;
        letter-spacing: 0.22em;
        color: #c8ff00;
        text-align: center;
        margin-bottom: 0.9rem;
    }

    /* ---- top status bar (chat view) ---- */
    .cm-status-bar {
        margin-top: 0;
        display: inline-block;
        background: #121212;
        border: 1px solid #1f1f1f;
        border-radius: 10px;
        padding: 0.55rem 0.9rem;
        font-family: "JetBrains Mono", monospace;
        font-size: 0.72rem;
        color: #6b6b6b;
    }
    .cm-status-bar b { color: #c8ff00; font-weight: 400; }

    /* ---- sidebar footer ---- */
    .cm-foot {
        font-family: "JetBrains Mono", monospace;
        font-size: 0.68rem;
        color: #3d3d3d;
        letter-spacing: 0.08em;
        margin-top: 2.4rem;
        text-align: center;
    }
    .cm-foot span { color: #c8ff00; }
</style>
""",
    unsafe_allow_html=True,
)

# ---------------- session state ----------------
if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None
if "messages" not in st.session_state:
    st.session_state.messages = []
if "pdf_name" not in st.session_state:
    st.session_state.pdf_name = None
if "show_upload" not in st.session_state:
    st.session_state.show_upload = False


def handle_process(uploaded_file):
    # process an uploaded pdf and swap the active vectorstore
    try:
        with st.status("Processing...", expanded=True) as status:
            def on_status(msg):
                status.write(msg)

            vectorstore, chunk_count, page_count = process_document(
                uploaded_file, on_status=on_status
            )
            status.update(label="Document indexed", state="complete")

        st.session_state.vectorstore = vectorstore
        st.session_state.pdf_name = uploaded_file.name
        st.session_state.chunk_count = chunk_count
        st.session_state.page_count = page_count
        st.session_state.show_upload = False
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": (
                    f"I've indexed **{uploaded_file.name}** — "
                    f"{chunk_count} chunks across {page_count} pages. "
                    "Ask me anything about it."
                ),
            }
        ]
        st.rerun()
    except Exception as e:
        st.error(f"Processing failed: {e}")


def upload_card(compact=False):
    # main-page upload card (compact = smaller version for chat view)
    uploaded_file = st.file_uploader(
        "Drop your PDF, TXT or MD file here",
        type=["pdf", "txt", "md"],
        label_visibility="collapsed",
        key="uploader_main",
    )
    process_clicked = st.button(
        "Process document",
        disabled=uploaded_file is None,
        use_container_width=True,
        key="process_main",
    )
    if process_clicked and uploaded_file is not None:
        handle_process(uploaded_file)
    return uploaded_file


# ---------------- sidebar ----------------
with st.sidebar:
    st.markdown(
        '<div class="cm-side-title">COURSEMATE <span>AI</span></div>'
        '<div class="cm-side-sub">document study companion</div>',
        unsafe_allow_html=True,
    )

    if st.session_state.vectorstore is not None:
        st.markdown(
            f'<div class="cm-status">FILE: <b>{st.session_state.pdf_name}</b><br>'
            f'{st.session_state.chunk_count} chunks &middot; '
            f'{st.session_state.page_count} pages</div>',
            unsafe_allow_html=True,
        )
        if st.button("New chat", use_container_width=True):
            st.session_state.messages = [
                {
                    "role": "assistant",
                    "content": (
                        f"Cleared the conversation. **{st.session_state.pdf_name}** "
                        "is still indexed — ask me anything."
                    ),
                }
            ]
            st.rerun()

    st.markdown(
        '<div class="cm-foot">GEMINI &middot; CHROMA &middot; <span>IN-MEMORY</span></div>',
        unsafe_allow_html=True,
    )

# ---------------- main ----------------
if st.session_state.vectorstore is None:
    # empty state: hero + upload card on the main page
    st.markdown(
        '<div class="cm-hero">'
        '<div class="cm-hero-tag">Rag-powered document chat</div>'
        "<h1>COURSEMATE <span>AI</span></h1>"
        "<p>Upload a PDF, TXT or MD file, then chat with it like a study buddy.</p>"
        '<div class="cm-hero-mono">'
        "<b>01</b> upload &nbsp;&rarr;&nbsp; "
        "<b>02</b> index &nbsp;&rarr;&nbsp; "
        "<b>03</b> ask anything"
        "</div></div>",
        unsafe_allow_html=True,
    )
    left, center, right = st.columns([1, 1.3, 1])
    with center:
        with st.container(border=True):
            st.markdown(
                '<div class="cm-upload-label">upload your document</div>',
                unsafe_allow_html=True,
            )
            upload_card()
else:
    # top bar: current pdf + toggle to upload a new one
    bar1, bar2 = st.columns([6, 2])
    with bar1:
        st.markdown(
            f'<div class="cm-status cm-status-bar">INDEXED: '
            f"<b>{st.session_state.pdf_name}</b> &middot; "
            f"{st.session_state.chunk_count} chunks</div>",
            unsafe_allow_html=True,
        )
    with bar2:
        label = (
            "Close upload" if st.session_state.show_upload else "Upload new document"
        )
        if st.button(label, use_container_width=True, key="toggle_upload"):
            st.session_state.show_upload = not st.session_state.show_upload
            st.rerun()

    if st.session_state.show_upload:
        left, center, right = st.columns([1, 1.3, 1])
        with center:
            with st.container(border=True):
                st.markdown(
                    '<div class="cm-upload-label">replace current document</div>',
                    unsafe_allow_html=True,
                )
                upload_card()

    # render chat history
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(
                f'<div class="cm-row cm-row-user">'
                f'<div class="cm-bubble cm-bubble-user">'
                f"{html.escape(msg['content'])}</div></div>",
                unsafe_allow_html=True,
            )
        else:
            with st.chat_message("assistant"):
                st.markdown(msg["content"])
                if "sources" in msg and msg["sources"]:
                    with st.expander(
                        f"Sources — {len(msg['sources'])} chunks"
                    ):
                        for src in msg["sources"]:
                            st.markdown(
                                f'<div class="cm-source">'
                                f"<b>PAGE {src['page']}</b><br>"
                                f"{html.escape(src['text'])}</div>",
                                unsafe_allow_html=True,
                            )

    # chat input
    query = st.chat_input("Ask anything about your document...")
    if query:
        # show user bubble immediately
        st.session_state.messages.append({"role": "user", "content": query})
        st.markdown(
            f'<div class="cm-row cm-row-user">'
            f'<div class="cm-bubble cm-bubble-user">'
            f"{html.escape(query)}</div></div>",
            unsafe_allow_html=True,
        )

        # assistant answer
        with st.chat_message("assistant"):
            try:
                with st.spinner("Searching your document..."):
                    history = st.session_state.messages[:-1]
                    answer, sources = answer_query(
                        st.session_state.vectorstore, history, query
                    )
                st.markdown(answer)
                if sources:
                    with st.expander(f"Sources — {len(sources)} chunks"):
                        for src in sources:
                            st.markdown(
                                f'<div class="cm-source">'
                                f"<b>PAGE {src['page']}</b><br>"
                                f"{html.escape(src['text'])}</div>",
                                unsafe_allow_html=True,
                            )
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer, "sources": sources}
                )
            except Exception as e:
                err = f"Something went wrong: {e}"
                st.error(err)
                st.session_state.messages.append(
                    {"role": "assistant", "content": err}
                )
