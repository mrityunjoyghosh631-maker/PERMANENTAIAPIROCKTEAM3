from flask import Flask, request, Response
from g4f.client import Client
import json

# Flask app initialize
app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False

# AI Client
client = Client()

# Developer Info
DEVELOPER_INFO = {
    "developer": "@anirbangamingz",
    "group": "https://t.me/rockbot9",
    "version": "v3.0"
}

# ✅ Home Route (Root "/")
@app.route("/", methods=["GET"])
def home():
    data = {
        "message": "anirban AI API is running.",
        "endpoint": "/get_ai?question=Your Question",
        "developer": DEVELOPER_INFO
    }
    return Response(
        json.dumps(data, ensure_ascii=False, indent=2),
        mimetype="application/json"
    )

# ✅ AI Query Route
@app.route("/get_ai", methods=["GET"])
def get_ai():
    question = request.args.get("question")

    # Agar question nahi diya toh error do
    if not question:
        data = {
            "status": False,
            "error": "Question parameter is required.",
            "developer": DEVELOPER_INFO
        }
        return Response(
            json.dumps(data, ensure_ascii=False, indent=2),
            mimetype="application/json",
            status=400
        )

    try:
        # AI se answer lo
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": question}]
        )
        answer = response.choices[0].message.content.strip()

        data = {
            "answer": answer,
            "question": question,
            "status": True,
            "developer": DEVELOPER_INFO
        }
        return Response(
            json.dumps(data, ensure_ascii=False, indent=2),
            mimetype="application/json"
        )

    except Exception as e:
        # Agar koi error aaye toh
        data = {
            "status": False,
            "error": str(e),
            "developer": DEVELOPER_INFO
        }
        return Response(
            json.dumps(data, ensure_ascii=False, indent=2),
            mimetype="application/json",
            status=500
        )

# 🔴 Yeh block sirf LOCAL run karne ke liye hai. Vercel isko ignore karega.
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)