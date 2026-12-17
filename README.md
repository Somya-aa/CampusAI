# CampusAI

A lightweight AI-powered college assistant web app built with **Flask** and the **Google Gemini API** (`google-genai`).

---

## Features

- Clean chat interface with Markdown formatting (`marked.js`) and typing indicator
- Multi-turn conversation memory stored in Flask sessions (capped to keep cookie size safe)
- One-click **Clear Chat** button to reset the conversation
- Environment variable configuration via `.env`

---

## Tech Stack

- **Backend:** Python 3, Flask
- **AI SDK:** `google-genai`
- **Frontend:** HTML, CSS, JavaScript (`marked.min.js`)

---

## Project Structure

```text
CampusAI/
│
├── static/
│   └── style.css
├── templates/
│   └── index.html
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Setup & Run

1. **Clone the repository**

```bash
git clone https://github.com/your-username/CampusAI.git
cd CampusAI
```

2. **Create and activate a virtual environment**

```bash
# For Windows
python -m venv venv
venv\Scripts\activate

# For macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Configure environment variables**

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
FLASK_SECRET_KEY=your_secret_key_here
```

*(Only `GEMINI_API_KEY` is required; `FLASK_SECRET_KEY` is optional for local use.)*

5. **Run the app**

```bash
python app.py
```

Open `http://127.0.0.1:5000` in your browser.
