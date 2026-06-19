from flask import Flask, request, jsonify
import g4f

app = Flask(__name__)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    msg = data.get("message", "")

    response = g4f.ChatCompletion.create(
        model=g4f.models.gpt_4o,
        messages=[
            {"role": "system", "content": "Ты ИИ помощник"},
            {"role": "user", "content": msg}
        ],
    )

    return jsonify({"reply": response})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
