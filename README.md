# 🤝 Personal Assistant

A smart personal assistant powered by **Streamlit** and **n8n** workflows. Chat with your AI assistant that can manage your calendar, emails, tasks, notes, and more.

## ✨ Features

- 💬 **Chat Interface** — Clean, real-time chat UI built with Streamlit
- 📅 **Calendar Management** — Create and manage calendar events
- 📧 **Email Assistant** — Read, summarize, and reply to emails
- ✅ **Task Management** — Manage your to-do lists
- 📝 **Quick Notes** — Create and update notes on the fly
- 💰 **Expense Tracking** — Track expenses and budgeting
- 🔍 **Information Lookup** — Ask questions on any topic

## 🏗️ Architecture

```
User → Streamlit (localhost:8501) → n8n Webhook (localhost:5678) → AI Response
```

The Streamlit app provides a chat frontend. When the user sends a message, it hits an n8n webhook which runs an AI-powered workflow and returns the response.

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| [Streamlit](https://streamlit.io/) | Frontend chat UI |
| [n8n](https://n8n.io/) | Backend workflow automation |
| Python 3.12+ | Runtime |

## 🚀 Getting Started

### Prerequisites

- Python 3.12 or higher
- n8n installed and running ([n8n docs](https://docs.n8n.io/))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/personal-assistant.git
   cd personal-assistant
   ```

2. **Install dependencies**
   ```bash
   pip install streamlit requests
   ```

3. **Start n8n** (in a separate terminal)
   ```bash
   n8n start
   ```

4. **Run the app**
   ```bash
   python -m streamlit run app.py
   ```

5. Open **http://localhost:8501** in your browser.

## 📁 Project Structure

```
personal-assistant/
├── app.py              # Main Streamlit application
├── main.py             # Entry point placeholder
├── test_webhook.py     # Webhook testing script

├── pyproject.toml      # Project config & dependencies
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## 📸 Usage

1. Make sure **n8n** is running with your workflow active.
2. Open the Streamlit app in your browser.
3. Type a message in the chat input box.
4. The assistant will respond using the n8n AI workflow.

### Example prompts:
- *"What's the weather like today?"*
- *"Schedule a meeting tomorrow at 3 PM"*
- *"Summarize my unread emails"*
- *"Add 'buy groceries' to my task list"*

## ⚠️ Configuration

Update the webhook URL in [app.py](app.py) if your n8n webhook URL is different:

```python
response = requests.post(
    "http://localhost:5678/webhook/<your-webhook-id>",
    params={"message": user_message},
)
```

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
