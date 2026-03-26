import os
from fastapi import FastAPI
from pydantic import BaseModel
from google import genai

# ENV (REQUIRED)
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "1"
os.environ["GOOGLE_CLOUD_PROJECT"] = "project-cloud-run-491420"
os.environ["GOOGLE_CLOUD_LOCATION"] = "us-central1"

app = FastAPI()

client = genai.Client()

class RequestBody(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "Summarizer Agent is running"}

@app.post("/summarize")
async def summarize(req: RequestBody):
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"Summarize this text:\n{req.text}"
        )
        return {"summary": response.text}
    except Exception as e:
        return {"error": str(e)}