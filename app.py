from flask import Flask, render_template, request, jsonify, send_from_directory
import os
from hazell_chat import chat_with_femboy

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

# Serve CSS directly from templates folder
@app.route("/style.css")
def serve_css():
    return send_from_directory(os.path.join(app.root_path, "templates"), "style.css")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")

    ai_message, mode = chat_with_femboy(user_message)

    return jsonify({"reply": ai_message, "mode": mode})

if __name__ == "__main__":
    app.run(debug=True)
