# AI-First CRM for Healthcare Professionals (HCP)

## Overview
An AI-powered CRM that lets medical reps log doctor interactions via:
- Manual form
- Conversational AI (auto-fills form)

## Features
- Log / Edit / View interactions
- AI chat → structured JSON
- Auto-fill form from AI
- FastAPI backend + React frontend
- Groq LLM integration

## Tech Stack
- Frontend: React, Axios
- Backend: FastAPI, SQLAlchemy
- DB: SQLite
- AI: Groq (Llama 3.3)

## Run Locally

### Backend
cd backend
uvicorn main:app --reload

### Frontend
cd frontend
npm install
npm start

## APIs
- POST /log-interaction
- GET /interactions
- PUT /edit-interaction/{id}
- POST /ai-log

## Flow
User text → FastAPI → AI (Groq) → JSON → Form → Save to DB

## Notes
- `.env` is ignored (store GROQ_API_KEY locally)