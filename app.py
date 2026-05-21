"""
AI Q&A over PDF — Powered by Google Gemini
-------------------------------------------
Upload any PDF and ask questions about its content.
The app extracts the text and uses Gemini to answer your queries.

Author : Kartik
Tech   : Streamlit · PyPDF2 · Google Generative AI (Gemini)
"""

import streamlit as st
import google.generativeai as genai
import PyPDF2
import io

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="PDF Q&A — AI Assistant",
    page_icon="📄",
    layout="centered",
)

st.title("📄 AI Q&A over PDF")
st.markdown(
    "Upload a PDF document and ask any question about its content. "
    "Powered by **Google Gemini**."
)

# ── Sidebar — API key ─────────────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Configuration")
    api_key = st.text_input(
        "Google Gemini API Key",
        type="password",
        help="Get a free key at https://aistudio.google.com/app/apikey",
    )
    st.markdown("---")
    st.markdown(
        "**How to get a free API key:**\n"
        "1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)\n"
        "2. Sign in with your Google account\n"
        "3. Click **Create API Key**\n"
        "4. Paste it above"
    )

# ── Helper: extract PDF text ──────────────────────────────────────────────────
def extract_text_from_pdf(uploaded_file) -> str:
    """Read all pages from the uploaded PDF and return plain text."""
    pdf_reader = PyPDF2.PdfReader(io.BytesIO(uploaded_file.read()))
    text = ""
    for page_num, page in enumerate(pdf_reader.pages):
        page_text = page.extract_text()
        if page_text:
            text += f"\n--- Page {page_num + 1} ---\n{page_text}"
    return text.strip()

# ── Helper: answer question with Gemini ───────────────────────────────────────
def answer_question(api_key: str, context: str, question: str) -> str:
    """Send the PDF context + user question to Gemini and return the answer."""
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")

    prompt = f"""You are a helpful assistant. Answer the user's question based ONLY on the 
document content provided below. If the answer is not in the document, say so clearly.

=== DOCUMENT CONTENT ===
{context[:12000]}  # Limit to avoid token overflow
========================

Question: {question}

Answer:"""

    response = model.generate_content(prompt)
    return response.text

# ── Main UI ───────────────────────────────────────────────────────────────────
uploaded_file = st.file_uploader("📂 Upload your PDF", type=["pdf"])

if uploaded_file is not None:
    with st.spinner("Reading PDF..."):
        pdf_text = extract_text_from_pdf(uploaded_file)

    st.success(f"✅ PDF loaded — {len(pdf_text):,} characters extracted.")

    with st.expander("📖 Preview extracted text"):
        st.text(pdf_text[:2000] + ("..." if len(pdf_text) > 2000 else ""))

    st.markdown("---")
    question = st.text_input("💬 Ask a question about the document")

    if st.button("🔍 Get Answer", use_container_width=True):
        if not api_key:
            st.error("⚠️ Please enter your Gemini API key in the sidebar.")
        elif not question.strip():
            st.warning("Please enter a question.")
        else:
            with st.spinner("Thinking..."):
                try:
                    answer = answer_question(api_key, pdf_text, question)
                    st.markdown("### 🤖 Answer")
                    st.markdown(answer)
                except Exception as e:
                    st.error(f"Error: {e}")

    # ── Chat history ──────────────────────────────────────────────────────────
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    if st.button("💾 Save Q&A to history"):
        if question:
            st.session_state.chat_history.append({"Q": question})

    if st.session_state.chat_history:
        st.markdown("---")
        st.markdown("### 📝 Chat History")
        for i, item in enumerate(st.session_state.chat_history, 1):
            st.markdown(f"**{i}. Q:** {item['Q']}")

else:
    st.info("👆 Upload a PDF to get started.")

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:grey;'>Built by Kartik · "
    "Powered by Google Gemini & Streamlit</p>",
    unsafe_allow_html=True,
)
