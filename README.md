# Summarizer Agent (ADK + Gemini + Cloud Run)

## Overview

This project implements a simple AI agent using Google's Agent Development Kit (ADK) and Gemini model. The agent is deployed on Google Cloud Run and provides text summarization via an HTTP API.

## Features

* Built using Google ADK
* Uses Gemini (gemini-2.5-flash) for inference
* Deployed on Google Cloud Run
* Exposes REST API endpoint for summarization

## Live API

Base URL:
https://summarizer-agent-559528084308.us-central1.run.app

## Endpoints

### 1. Health Check

GET /

Response:
{
"message": "Summarizer Agent is running"
}

---

### 2. Summarize Text

POST /summarize

Request Body:
{
"text": "Your input text here"
}

Response:
{
"summary": "Summarized text output"
}

---

## Tech Stack

* Python
* FastAPI
* Google ADK
* Gemini Model (Vertex AI)
* Google Cloud Run

---

## How It Works

1. User sends text input via POST request
2. FastAPI receives request
3. ADK Runner processes input using Gemini
4. Response is returned as summarized text

---

## Run Locally

### 1. Create virtual environment

uv venv
source .venv/bin/activate

### 2. Install dependencies

pip install -r requirements.txt

### 3. Run server

uvicorn main:app --host 0.0.0.0 --port 8080

---

## Deployment

The project is deployed using:
gcloud run deploy summarizer-agent --source .

---

## Author

Mohit Janbandhu
