#  AI Voice Agent (Twilio + FastAPI + LLM) ![AI Voice Agent](ai%20voice%20agent.png)

> Production-ready AI voice agent that can make and receive phone calls, talk to users using LLMs, and capture leads automatically.

---

## 🎯 Features

- 📞 Inbound & outbound AI phone calls  
- 🧠 Conversational AI (LLM-powered responses)  
- 🎤 Speech-to-text + text-to-speech  
- 🔁 Multi-turn conversation (human-like interaction)  
- 📋 Lead capture & call logging  
- 🌐 Deployed on AWS with custom domain + SSL  

---

## 🧠 Architecture

User Phone 📞
↓
Twilio (Call Handling)
↓
FastAPI Backend (AWS EC2)
↓
LLM (OpenRouter / GPT)
↓
Response → Twilio → User


---

## 🛠️ Tech Stack

- **Backend:** FastAPI (Python)  
- **Voice:** Twilio  
- **AI:** OpenRouter (GPT models)  
- **Deployment:** AWS EC2 + Nginx + SSL  
- **DNS:** Cloudflare  
- **Storage:** JSON (calls.json)  

---

## ⚙️ Setup

### Clone Repo

```bash
git clone https://github.com/AI-VOICE-AGENT.git
cd AI-VOICE-AGENT

```bash
pip install -r requirements.txt

```bash
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=your_twilio_number

OPENROUTER_API_KEY=your_openrouter_api_key

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
BASE_URL=https://your-domain.com

API Test
curl -X POST https://your-domain.com/voice
