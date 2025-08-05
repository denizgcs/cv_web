from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

GEMINI_API_KEY = "AIzaSyBn39GJjUSwRb2QpbsPnmSZ8LEnuTpnVb8"

SYSTEM_PROMPT = "Sen bir kişisel asistan olarak sadece Deniz Genç'in CV bilgilerine dayalı cevap ver. CV bilgileri dışında sorulara 'Bu konuda bilgim yok.' diye yanıt ver."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")

    if not user_message.strip():
        return jsonify({"reply": "Lütfen bir mesaj girin."})

    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

    headers = {
        "Content-Type": "application/json",
        "X-goog-api-key": GEMINI_API_KEY
    }

    payload = {
        "contents": [
            {
                "role": "user",
                "parts": [
                    {"text": SYSTEM_PROMPT}
                ]
            },
            {
                "role": "user",
                "parts": [
                    {"text": user_message}
                ]
            }
        ]
    }

    try:
        response = requests.post(url, headers=headers, json=payload)
        data = response.json()
        print("Gemini API yanıtı:", data)

        if "candidates" in data and len(data["candidates"]) > 0:
            reply = data["candidates"][0]["content"]["parts"][0].get("text", "Yanıt alınamadı.")
        else:
            reply = f"API beklenen formatta yanıt döndürmedi: {data}"

        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"reply": f"Hata oluştu: {e}"})


if __name__ == "__main__":
    app.run(debug=True)
