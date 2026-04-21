# ⚖️ The Merchant of Venice — Q&A App

A beautifully themed Streamlit app that lets you ask questions about Shakespeare's _The Merchant of Venice_ and receive answers with citations drawn directly from the source PDF — powered by a RAG (Retrieval-Augmented Generation) backend.

---

## ✨ Features

- 🎨 **Dark parchment UI** — Renaissance-inspired design with Playfair Display typography, gold accents, and a Portia & Shylock painting as the hero banner
- 💬 **Natural language Q&A** — Ask anything about the play in plain English
- 📜 **PDF Citations** — Every answer surfaces the exact source chunks retrieved from the document
- ⚡ **Quick-start pills** — One-click example questions to get started instantly
- 📱 **Fully responsive** — Works seamlessly on mobile and desktop

---

## 🗂️ Project Structure

```
merchant-of-venice-qa/
├── merchant_of_venice_app.py   # Main Streamlit application
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

---

## ⚙️ Local Setup

### Prerequisites

- Python 3.9 or higher
- pip

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/merchant-of-venice-qa.git
cd merchant-of-venice-qa

# 2. (Optional) Create a virtual environment
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run merchant_of_venice_app.py
```

The app will open at `http://localhost:8501`.

---

## 🚀 Deploy to Streamlit Community Cloud (Free)

### Step 1 — Push to GitHub

Make sure all three files (`merchant_of_venice_app.py`, `requirements.txt`, `README.md`) are in the **root** of a **public** GitHub repository.

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/<your-username>/merchant-of-venice-qa.git
git push -u origin main
```

### Step 2 — Connect to Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with your GitHub account
2. Click **New app**
3. Fill in the form:
   | Field | Value |
   |---|---|
   | Repository | `<your-username>/merchant-of-venice-qa` |
   | Branch | `main` |
   | Main file path | `merchant_of_venice_app.py` |
4. Click **Deploy**

Your app will be live in ~60 seconds at a URL like:

```
https://<your-app-name>.streamlit.app
```

---

## 🔌 API Reference

The app calls the following RAG endpoint:

| Property         | Value                                                  |
| ---------------- | ------------------------------------------------------ |
| **URL**          | `https://rag-app-186872486441.asia-south1.run.app/ask` |
| **Method**       | `POST`                                                 |
| **Content-Type** | `application/json`                                     |

### Request Body

```json
{
  "question": "Who is Shylock?"
}
```

### Response Body

```json
{
  "answer": "Shylock is a Jewish moneylender in Venice...",
  "contexts": ["Shylock has a complicated relationship with Antonio...", "..."]
}
```

The `contexts` array contains the PDF chunks retrieved to generate the answer — these are rendered as numbered citations in the UI.

---

## 🛠️ Customisation

| What to change    | Where                                                    |
| ----------------- | -------------------------------------------------------- |
| API endpoint URL  | Line with `API_URL = ...` in `merchant_of_venice_app.py` |
| Example questions | `EXAMPLE_QUESTIONS` list near the top of the file        |
| Hero image        | `url('...')` inside `.hero` CSS block                    |
| Colour scheme     | CSS variables / hex values in the `<style>` block        |
| App title / quote | Hero HTML and footer HTML at the bottom                  |

---

## 📦 Dependencies

| Package     | Purpose                   |
| ----------- | ------------------------- |
| `streamlit` | Web app framework         |
| `requests`  | HTTP calls to the RAG API |

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

> _"The quality of mercy is not strained."_ — Portia, Act IV, Scene 1
