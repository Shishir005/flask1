from fastapi import FastAPI, Request
import openai
import os
from dotenv import load_dotenv
from openai import AzureOpenAI
import os
load_dotenv()
# Azure OpenAI Configuration
DEPLOYMENT_NAME = "gpt-4o-mini"
app = FastAPI()
@app.get("/")
def read_root():
    return {"message": "🚀 Azure LLM Bot API is running!"}

@app.post("/api/messages")
async def handle_message(request: Request):
    body = await request.json()
    client = AzureOpenAI(
        api_key=os.getenv("AZURE_OPENAI_KEY"),
        api_version=os.getenv("API_VERSION"),
        azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
    )
    user_text = body.get("text", "who is the prime minister of india")
    if not user_text:
        return {"type": "message", "text": "No input text provided."}

    try:
        # Call Azure OpenAI
        response = client.chat.completions.create(
            model=DEPLOYMENT_NAME,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "who is the prime minister of india?"}
            ]
        )
        reply = response.choices[0].message.content

    except Exception as e:
        reply = f"❌ OpenAI Error: {str(e)}"

    return {
        "type": "message",
        "text": reply
    }
