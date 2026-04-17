from fastapi import FastAPI, Request
from fastapi.responses import Response
from twilio.twiml.voice_response import VoiceResponse, Gather
from twilio.rest import Client
from dotenv import load_dotenv
import requests
import os
import json
from datetime import datetime

load_dotenv()

app = FastAPI()

# 🔑 ENV VARIABLES
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("BASE_URL")

twilio_client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

DATA_FILE = "calls.json"


# 🔹 SAVE CALL DATA
def save_call(phone, user_input, ai_reply):
    data = []
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append({
        "phone": phone,
        "user": user_input,
        "ai": ai_reply,
        "time": str(datetime.now())
    })

    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


# 🔹 BUSINESS LOGIC + AI
def get_ai_response(user_input: str) -> str:
    user_input_lower = user_input.lower()

    # 🏠 REAL ESTATE
    if "2bhk" in user_input_lower:
        return "Our 2BHK flats start from 50 lakhs."

    if "3bhk" in user_input_lower:
        return "3BHK flats start from 75 lakhs."

    # 🔨 RENOVATION
    if "kitchen" in user_input_lower:
        return "Kitchen renovation starts from 1.5 lakh."

    if "painting" in user_input_lower:
        return "Painting costs around 25 rupees per square foot."

    if "renovation" in user_input_lower:
        return "Full house renovation starts from 3 lakhs."

    # 📋 LEAD CAPTURE
    if "interested" in user_input_lower or "book" in user_input_lower:
        return "Great! Please share your name and phone number."

    # 🤖 AI fallback
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-4o-mini",
        "messages": [
            {"role": "system", "content": "You are a real estate assistant. Keep answers short."},
            {"role": "user", "content": user_input}
        ]
    }

    response = requests.post(url, headers=headers, json=data)
    result = response.json()

    return result["choices"][0]["message"]["content"]


# 📞 INBOUND CALL
@app.post("/voice")
async def voice():
    response = VoiceResponse()

    gather = Gather(input="speech", action="/process", method="POST")
    gather.say("Hello! Welcome. How can I help you?")
    response.append(gather)

    return Response(content=str(response), media_type="application/xml")


# 🔁 PROCESS SPEECH
@app.post("/process")
async def process(request: Request):
    form = await request.form()

    user_input = form.get("SpeechResult", "")
    phone = form.get("From", "unknown")

    ai_reply = get_ai_response(user_input)

    # 💾 SAVE DATA
    save_call(phone, user_input, ai_reply)

    response = VoiceResponse()

    gather = Gather(input="speech", action="/process", method="POST")
    gather.say(ai_reply)
    response.append(gather)

    return Response(content=str(response), media_type="application/xml")


# 📤 OUTBOUND CALL
@app.get("/call")
def make_call(to_number: str):
    call = twilio_client.calls.create(
        to=to_number,
        from_=TWILIO_PHONE_NUMBER,
        url=f"{BASE_URL}/outbound"
    )
    return {"status": "calling"}


# 🔊 OUTBOUND VOICE
@app.post("/outbound")
async def outbound():
    response = VoiceResponse()
    response.say("Hello! This is a follow up regarding your property inquiry.")
    return Response(content=str(response), media_type="application/xml")
