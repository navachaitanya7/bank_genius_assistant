
---

## 📄 `README.md` for Your Project

```markdown
# 🏦 Bank Genius Assistant

![Bank Genius Assistant Screenshot](finPilotscreenshort.jpg.png)

The **Bank Genius Assistant** is a Streamlit-powered AI chatbot that helps users understand banking and finance concepts, especially in the Indian context. It uses a large language model hosted on Hugging Face (`DeepSeek-R1-Distill-Qwen-32B`) to respond to real user queries.

---

## 🚀 Features

- ✅ Ask questions about Indian banking (FD, UPI, savings, etc.)
- ✅ Clean and responsive user interface
- ✅ Powered by Hugging Face Transformers
- ✅ Secure Hugging Face token integration via `secrets.toml`
- ✅ Beginner-friendly for finance learners

---

## 🛠️ Technologies Used

- [Streamlit](https://streamlit.io/)
- [Python](https://www.python.org/)
- [Hugging Face Transformers](https://huggingface.co/)
- [Hugging Face Inference API](https://huggingface.co/inference-api)

---

## 📁 Folder Structure

```

bank\_genius\_assistant/
├── bank\_genius\_assistant.py           # Main Streamlit app
├── banking\_faq\_dataset\_clean.csv      # CSV dataset with sample Q\&A
├── .streamlit/
│   └── secrets.toml                   # API token storage (not pushed)
├── venv/                              # Python virtual environment
├── README.md                          # This file
└── .gitignore                         # Ignores venv, cache, secrets, etc.

````

---

## 🔒 Setup `secrets.toml`

Inside `.streamlit/secrets.toml`:

```toml
[api]
hf_token = "your_huggingface_token_here"
````

> 🔐 Never share your Hugging Face token publicly.

---

## 📦 Installation & Run (VS Code + PowerShell)

```bash
# Step 1: Clone the project (after you upload to GitLab)
git clone https://gitlab.com/YOUR_USERNAME/bank-genius-assistant.git
cd bank-genius-assistant

# Step 2: Create a virtual environment
python -m venv venv
.\venv\Scripts\activate

# Step 3: Install dependencies
pip install streamlit requests

# Step 4: Run the Streamlit app
streamlit run bank_genius_assistant.py
```

---

## ✍️ Sample Questions You Can Ask

* What is a fixed deposit
* How to block lost debit card
* What is the full form of SBI
* What is net banking
* How to apply for a personal loan

---

## 🧠 Model Info

* **Model**: `deepseek-ai/DeepSeek-R1-Distill-Qwen-32B`
* **Hugging Face Link**: [Chat Assistant](https://hf.co/chat/assistant/685bba3d1278f2578e518c1d)

---

## 🤝 Contributing

Pull requests are welcome. If you’d like to improve the dataset, UI, or add features, feel free to fork the repo and raise a PR.

---

## 🛡️ License

This project is intended for educational and personal use. Please follow Hugging Face model licensing guidelines when deploying publicly.

---

> Built with ❤️ using Streamlit and Hugging Face

```
im

---
