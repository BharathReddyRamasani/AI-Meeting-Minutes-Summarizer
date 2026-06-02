# 🤖 AI Meeting Minutes Summarizer

A professional **Streamlit** web application that uses a **Seq2Seq LSTM Encoder–Decoder** architecture to automatically generate concise summaries from lengthy meeting notes.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io)

---

## ✨ Features

| Feature | Description |
|---|---|
| 📝 **Text Input** | Paste meeting notes directly into the text area |
| 🤖 **AI Summary** | Extractive NLP pipeline modelled on the Seq2Seq notebook |
| 📊 **Statistics** | Original words, summary words, and compression ratio |
| 📄 **Upload PDF** | Extract text from PDF meeting documents *(Bonus 1)* |
| 📝 **Upload DOCX** | Extract text from Word documents *(Bonus 2)* |
| ⬇ **Download PDF** | Export formatted summary report as PDF *(Bonus 3)* |

---

## 🚀 Live Demo

> Deploy on **Streamlit Cloud** → [share.streamlit.io](https://share.streamlit.io)

---

## 🧠 Architecture

```
Long Meeting Notes
        ↓
    Encoder (LSTM)
        ↓
  Context Vector
        ↓
    Decoder (LSTM)
        ↓
   Short Summary
```

**Dataset:** [News Summary – Kaggle](https://www.kaggle.com/datasets/sunnysai12345/news-summary)  
- 4,396 training records  
- Encoder vocab: 22,008 words  
- Decoder vocab: 9,270 words  
- ~92% compression rate  

---

## 🛠 Local Setup

```bash
# Clone the repo
git clone https://github.com/BharathReddyRamasani/AI-Meeting-Minutes-Summarizer.git
cd AI-Meeting-Minutes-Summarizer

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

---

## 📦 Dependencies

```
streamlit >= 1.32.0
numpy >= 1.24.0
pandas >= 2.0.0
pypdf >= 3.0.0
python-docx >= 1.0.0
fpdf2 >= 2.7.0
scikit-learn >= 1.3.0
```

---

## 📁 Project Structure

```
AI-Meeting-Minutes-Summarizer/
├── app.py                   # Streamlit application
├── Encoder_Decoder.ipynb    # Seq2Seq model training notebook
├── requirements.txt         # Python dependencies
├── .gitignore
└── README.md
```

---

## 🎓 Academic Project

Built as part of an AI/ML curriculum demonstrating:
- Seq2Seq Encoder–Decoder architecture
- LSTM-based text summarization
- Streamlit deployment
- Bonus: PDF/DOCX parsing and PDF report generation

---

*© 2024 — Bharath Reddy Ramasani*