import os

from flask import Flask, render_template, request, jsonify, session
from dotenv import load_dotenv
from google import genai

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "campusai-secret-key")
MAX_HISTORY = 16
SYSTEM_INSTRUCTION = (
    "You are CampusAI, a helpful, friendly college assistant. "
    "Help students with studies, programming, exam prep, and campus life. "
    "Give clear, concise explanations and use Markdown formatting when helpful."
)

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/history", methods=["GET"])
def get_history():
    return jsonify({
        "history": session.get("conversation", [])
    })


@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json(silent=True) or {}
    question = (data.get("question") or "").strip()

    if not question:
        return jsonify({
            "answer": "Please enter a question."
        }), 400

    conversation = list(session.get("conversation", []))

    conversation.append({
        "role": "user",
        "parts": [
            {"text": question}
        ]
    })

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=conversation[-MAX_HISTORY:],
            config=genai.types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION
            ),
        )

    except Exception as e:
        print("Gemini Error:", e)

        return jsonify({
            "answer": "Sorry, I'm temporarily unavailable. Please try again."
        }), 500

    answer_text = response.text or "Sorry, I couldn't generate a response."

    conversation.append({
        "role": "model",
        "parts": [
            {"text": answer_text}
        ]
    })

    session["conversation"] = conversation[-MAX_HISTORY:]

    return jsonify({
        "answer": answer_text
    })

@app.route("/clear", methods=["POST"])
def clear_chat():

    session.pop("conversation", None)

    return jsonify({
        "message": "Chat cleared"
    })


if __name__ == "__main__":
    app.run(debug=True)