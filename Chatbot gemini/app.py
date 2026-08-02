from flask import Flask, render_template, request, jsonify
from chatbot import ask_ai

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    message = request.json.get("message")

    answer = ask_ai(message)

    return jsonify({
        "reply": answer
    })


if __name__ == "__main__":
    app.run(debug=True)