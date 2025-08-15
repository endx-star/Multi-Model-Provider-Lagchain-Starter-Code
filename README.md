# Multi-Provider AI Starter Project

A beginner-friendly Python starter to chat with AI models from **Groq**, **Google Gemini**, or **OpenAI** — all using one codebase.  
Switch providers by changing a single value in your `.env` file.

---

## 📂 Project Structure

Multi_Model_Provider_AI_Starter_Code/
│── main.py # Main Python script
│── .env # Your API keys and settings (do not share)
│── requirements.txt # Python dependencies
│── README.md # Project documentation

````

---

## 🛠 Features

- ✅ Supports **Groq**, **Google Gemini**, and **OpenAI**
- ✅ Change provider without touching the code (just edit `.env`)
- ✅ Beginner-friendly, with clear comments
- ✅ Works in **VS Code** or any terminal

---

## 📋 Requirements

- **Python 3.8+**
- API key for at least one provider:
  - [Groq API Key](https://console.groq.com/)
  - [Google Gemini API Key](https://aistudio.google.com/app/apikey)
  - [OpenAI API Key](https://platform.openai.com/account/api-keys)

---

## 🚀 Installation & Setup

1. **Clone the Project**

   ```bash
   git clone https://github.com/endx-star/Multi-Model-Provider-Lagchain-Starter-Code.git
   cd Multi_Model_Provider_AI_Starter_Code
````

2. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**

   - Copy `.env` and fill in your API keys:
     ```
     PROVIDER=groq         # or 'google' or 'openai'
     GROQ_API_KEY=sk_groq_your_key_here
     GOOGLE_API_KEY=your_google_key_here
     OPENAI_API_KEY=sk_openai_your_key_here
     GROQ_MODEL=llama3-8b-8192
     GOOGLE_MODEL=gemini-1.5-flash
     OPENAI_MODEL=gpt-4o-mini
     ```

---

## 💡 Usage

Run the main script:

```bash
python main.py
```

- Enter your question when prompted.
- The script will use the provider set in `.env` and display the AI's response.

---

## 📝 Example

```
Enter your question: What is LangChain?
[INFO] Sending request...

======== AI RESPONSE ========
LangChain is a framework for developing applications powered by language models...
=============================
```

---

## 🧩 How It Works

- Reads the `PROVIDER` variable from `.env`
- Loads the appropriate model and API key
- Sends your question to the selected provider
- Prints the AI's response

---

## 📄 License

MIT License

---

## 🤝 Contributing

Pull requests and suggestions are welcome!

---

## 📫 Contact

For questions, open an issue or contact
