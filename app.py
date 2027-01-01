import os
import requests
from flask import Flask, render_template, request, jsonify, Response
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
API_KEY = os.getenv("ELEVENLABS_API_KEY", "").strip()
API_BASE = "https://api.elevenlabs.io/v1"

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/api/status")
def status():
    return jsonify({"configured": bool(API_KEY)})

@app.get("/api/voices")
def voices():
    if not API_KEY:
        return jsonify(error="সার্ভারে ElevenLabs API Key যোগ করা হয়নি। README দেখুন।"), 400
    try:
        r = requests.get(f"{API_BASE}/voices",
                         headers={"xi-api-key": API_KEY}, timeout=30)
        if not r.ok:
            return jsonify(error=f"ElevenLabs ({r.status_code}): {r.text[:400]}"), r.status_code
        items = r.json().get("voices", [])
        return jsonify(voices=[
            {"voice_id": v.get("voice_id", ""), "name": v.get("name", "Voice")}
            for v in items if v.get("voice_id")
        ])
    except requests.RequestException:
        return jsonify(error="ElevenLabs-এর সঙ্গে সংযোগ করা যায়নি। ইন্টারনেট ও সার্ভার পরীক্ষা করুন।"), 502

@app.post("/api/tts")
def tts():
    if not API_KEY:
        return jsonify(error="সার্ভারে ElevenLabs API Key যোগ করা হয়নি।"), 400
    body = request.get_json(silent=True) or {}
    text = (body.get("text") or "").strip()
    voice_id = (body.get("voice_id") or "").strip()
    if not text:
        return jsonify(error="বাংলা লেখা লিখুন।"), 400
    if not voice_id:
        return jsonify(error="একটি Voice নির্বাচন করুন।"), 400
    if len(text) > 5000:
        return jsonify(error="একবারে সর্বোচ্চ ৫,০০০ অক্ষর দিন।"), 400
    try:
        r = requests.post(
            f"{API_BASE}/text-to-speech/{voice_id}",
            params={"output_format": "mp3_44100_128"},
            headers={"xi-api-key": API_KEY, "Content-Type": "application/json"},
            json={"text": text, "model_id": "eleven_multilingual_v2"},
            timeout=120
        )
        if not r.ok:
            try:
                detail = r.json().get("detail", {}).get("message", "অনুরোধটি সফল হয়নি।")
            except Exception:
                detail = "অনুরোধটি সফল হয়নি।"
            return jsonify(error=f"ElevenLabs ({r.status_code}): {detail}"), r.status_code
        return Response(
            r.content, mimetype="audio/mpeg",
            headers={"Content-Disposition": 'attachment; filename="bangla_voice.mp3"'}
        )
    except requests.RequestException:
        return jsonify(error="ভয়েস সার্ভিসে সংযোগ করা যায়নি। আবার চেষ্টা করুন।"), 502

if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=False)
