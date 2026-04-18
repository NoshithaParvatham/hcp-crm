# AI-First CRM for Healthcare Professionals

## Overview
This project is an AI-powered CRM system that allows medical representatives to log interactions with doctors using both manual input and AI-based chat.

## Features
- Log interactions manually
- AI-powered chat to auto-fill data
- CRUD operations
- LLM integration (Groq API)
- FastAPI backend
- React frontend

## Tech Stack
- Frontend: React
- Backend: FastAPI
- Database: SQLite
- AI: Groq LLM (Llama 3.3)

## How to Run

### Backend
cd backend
uvicorn main:app --reload

### Frontend
cd frontend
npm install
npm start

## API Endpoints
- POST /log-interaction
- GET /interactions
- PUT /edit-interaction/{id}
- POST /ai-log

## AI Flow
User Input → AI Agent → LLM → Structured Data → UI

## Author
Your Name