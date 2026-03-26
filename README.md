# Summarizer Agent (ADK + Gemini + Cloud Run)

## Overview

This project implements a simple AI agent using **Google Agent Development Kit (ADK)** and the **Gemini model**.
The agent is deployed on **Google Cloud Run** and provides **text summarization via an HTTP API**.

It is designed as a minimal, production-ready example focusing on **agent structure, deployment, and API interaction**.

---

## Live API

Base URL:

[https://summarizer-agent-559528084308.us-central1.run.app](https://summarizer-agent-559528084308.us-central1.run.app)
---

## Features

* Built using **Google ADK**
* Uses **Gemini (gemini-2.5-flash)** for inference
* Deployed on **Google Cloud Run**
* Exposes a **REST API endpoint**
* Lightweight and easy to extend

---

## API Endpoints

### 1. Health Check

**GET /**

```json
{
  "message": "Summarizer Agent is running"
}
```

---

### 2. Summarize Text

**POST /summarize**

#### Request Body

```json
{
  "text": "Artificial Intelligence is transforming industries by automating tasks and improving decision making."
}
```

#### Response

```json
{
  "summary": "AI is transforming industries by automating tasks and improving decision making."
}
```

---

## Example Request

```bash
curl -X POST https://summarizer-agent-559528084308.us-central1.run.app/summarize \
-H "Content-Type: application/json" \
-d '{"text": "Artificial Intelligence is transforming industries by automating tasks and improving decision making."}'
```

---

## Architecture

```
Client (Postman / curl)
        │
        ▼
FastAPI (main.py)
        │
        ▼
ADK Runner
        │
        ▼
Gemini Model (Vertex AI)
        │
        ▼
JSON Response (Summary)
```

---

## Project Structure

```
summarizer-agent/
│
├── agent.py          # ADK agent definition
├── main.py           # FastAPI server
├── requirements.txt  # Dependencies
├── Dockerfile        # Cloud Run container config
├── .env              # Environment variables
└── README.md         # Documentation
```

---

## How It Works

1. User sends a POST request with input text
2. FastAPI receives the request
3. ADK Runner processes input using Gemini
4. Model generates summary
5. Response is returned as JSON

---

## Run Locally

### 1. Create virtual environment

```
uv venv
source .venv/bin/activate
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run server

```
uvicorn main:app --host 0.0.0.0 --port 8080
```

---

## Deployment

Deployed using:

```
gcloud run deploy summarizer-agent --source . --region us-central1 --allow-unauthenticated
```

---

## Tech Stack

* Python
* FastAPI
* Google ADK
* Gemini (Vertex AI)
* Google Cloud Run

---

## Problem Statement Mapping

| Requirement      | Implementation   |
| ---------------- | ---------------- |
| Single AI agent  | Summarizer Agent |
| ADK used         | Yes              |
| Gemini model     | gemini-2.5-flash |
| HTTP endpoint    | /summarize       |
| Cloud deployment | Cloud Run        |
| Returns response | JSON summary     |

---

## Author

**Mohit Janbandhu**
