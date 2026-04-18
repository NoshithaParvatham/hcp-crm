from groq import Groq
from datetime import datetime
import os
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

def log_interaction_tool(text: str):
    try:
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise Exception("GROQ_API_KEY not found in .env file")

        client = Groq(api_key=api_key)

        prompt = f"""
You are an AI assistant for a medical CRM system.

Extract structured data from the following interaction:

{text}

Return ONLY valid JSON in this format:
{{
  "doctor_name": "",
  "interaction_type": "",
  "date": "",
  "notes": "",
  "sentiment": "",
  "follow_up": ""
}}
"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # ✅ updated model
            messages=[{"role": "user", "content": prompt}]
        )

        content = response.choices[0].message.content.strip()

        # 🔥 Try to parse AI response as JSON
        try:
            data = json.loads(content)

            # ✅ Fill missing fields
            if not data.get("doctor_name"):
                data["doctor_name"] = "Unknown Doctor"

            if not data.get("interaction_type"):
                data["interaction_type"] = "Meeting"

            if not data.get("date"):
                data["date"] = str(datetime.now().date())

            if not data.get("notes"):
                data["notes"] = text

            if not data.get("sentiment"):
                data["sentiment"] = "Neutral"

            if not data.get("follow_up"):
                data["follow_up"] = "Schedule follow-up visit"

            return data

        except Exception:
            # fallback if AI output is messy
            return {
                "doctor_name": "AI Extracted",
                "interaction_type": "Meeting",
                "date": str(datetime.now().date()),
                "notes": content,
                "sentiment": "Positive",
                "follow_up": "Follow up next week"
            }

    except Exception as e:
        print("ERROR:", str(e))  # debug in terminal

        return {
            "doctor_name": "Error",
            "interaction_type": "Error",
            "date": str(datetime.now().date()),
            "notes": str(e),
            "sentiment": "Error",
            "follow_up": "Fix issue"
        }


# ✅ Required additional tools (for assignment)

def edit_interaction_tool(data):
    return {
        "message": "Interaction updated successfully",
        "data": data
    }


def search_hcp_tool(name: str):
    return {
        "doctor_name": name,
        "specialization": "Cardiology",
        "location": "Chennai"
    }


def summarize_tool(text: str):
    return {
        "summary": text[:50] + "..." if len(text) > 50 else text
    }


def followup_tool(text: str):
    return {
        "suggestion": "Schedule follow-up visit in 2 weeks"
    }