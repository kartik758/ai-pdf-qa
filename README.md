# 📄 AI Q&A over PDF

An AI-powered web application that lets you upload any PDF and ask questions about its content in natural language. Built using **Google Gemini (LLM)** and **Streamlit**.

---

## 🚀 Features

- 📂 Upload any PDF document
- 💬 Ask natural language questions about the document
- 🤖 Get accurate, context-aware answers powered by Gemini 1.5 Flash
- 📖 Preview extracted text from the PDF
- 📝 Save your Q&A session history

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend / UI | Streamlit |
| LLM | Google Gemini 1.5 Flash |
| PDF Parsing | PyPDF2 |
| Language | Python 3.9+ |

---

## ⚙️ Setup & Run

### 1. Clone the repository
```bash
git clone https://github.com/kartik758/ai-pdf-qa.git
cd ai-pdf-qa
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Get a free Gemini API key
- Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
- Sign in and click **Create API Key**
- Copy the key

### 4. Run the app
```bash
streamlit run app.py
```

Then open [http://localhost:8501](http://localhost:8501) in your browser, paste your API key in the sidebar, upload a PDF, and start asking questions!

---

## 📸 How It Works

1. User uploads a PDF → text is extracted using **PyPDF2**
2. User types a question → sent to **Gemini 1.5 Flash** with the PDF content as context
3. Gemini returns a precise, document-grounded answer
4. Answers are displayed instantly in the Streamlit UI

---

## 📁 Project Structure

```
ai-pdf-qa/
├── app.py            # Main Streamlit application
├── requirements.txt  # Python dependencies
└── README.md         # Project documentation
```

---

## 🔑 Environment Variables (Optional)

Instead of entering the API key in the UI each time, you can set it as an environment variable:

```bash
export GOOGLE_API_KEY="your_key_here"
```

---

## 🙋 Author

**Kartik** — B.Tech CS & AI/ML | [LinkedIn](https://www.linkedin.com/in/kartik23-1a56b129a)

---

## 📄 License

MIT License — free to use and modify.
