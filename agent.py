import os
import logging
import datetime
import google.cloud.logging
from google.cloud import datastore
from dotenv import load_dotenv

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
from mcp.server.fastmcp import FastMCP

# --- ADK Specific Imports ---
from google.adk import Agent, SequentialAgent
from google.adk.tools.tool_context import ToolContext

# --- 1. Setup Logging & Environment ---
try:
    cloud_logging_client = google.cloud.logging.Client()
    cloud_logging_client.setup_logging()
except Exception:
    logging.basicConfig(level=logging.INFO)

load_dotenv()
model_name = os.getenv("MODEL", "gemini-1.5-pro")

# Pulling values from the .env file you already updated
DB_ID = os.environ.get("DB_ID", "gensana")
PROJECT_ID = os.environ.get("PROJECT_ID", "sahana-490907")
model_name = os.environ.get("MODEL", "gemini-2.5-flash")

# Initialize Datastore
db = datastore.Client(project=PROJECT_ID, database=DB_ID)

# --- 2. ADK COMPLIANT TOOLS ---

def add_meal_log(food_item: str, calories: int) -> str:
    """Saves meal data to the specific Cloud Datastore ID."""
    try:
        key = db.key("FitnessLog")
        log_entry = datastore.Entity(key=key)
        log_entry.update({
            'food_item': food_item,
            'calories': calories,
            'timestamp': datetime.datetime.now()
        })
        db.put(log_entry)
        return f"ADK Success: '{food_item}' logged to {DB_ID}."
    except Exception as e:
        return f"ADK DB Error: {str(e)}"

def view_daily_progress() -> str:
    """Fetches total calories for the day."""
    try:
        query = db.query(kind='FitnessLog')
        results = list(query.fetch())
        total = sum(item.get('calories', 0) for item in results)
        return f"Progress for {DB_ID}: Total calories today is {total} kcal."
    except Exception as e:
        return f"ADK Retrieval Error: {str(e)}"

# --- 3. ADK MULTI-AGENT ORCHESTRATION ---

nutrition_agent = Agent(
    name="nutrition_agent",
    model=model_name,
    description="Specialist in caloric tracking and Indian food data.",
    instructions=f"Use 'add_meal_log' to save data to database {DB_ID}.",
    tools=[add_meal_log, view_daily_progress]
)

head_coach = Agent(
    name="head_coach",
    model=model_name,
    description="The lead motivator and summary agent.",
    instructions="Review the data from nutrition_agent and give Sahana a professional fitness tip."
)

fitness_workflow = SequentialAgent(
    name="fitness_workflow",
    agents=[nutrition_agent, head_coach]
)

# --- 4. FASTAPI ENDPOINT ---
app = FastAPI()

class ChatRequest(BaseModel):
    prompt: str

@app.post("/api/v1/fitness/chat")
async def chat(request: ChatRequest):
    try:
        # Running the ADK Workflow
        response = fitness_workflow.run(request.prompt)
        return {
            "status": "success",
            "reply": response.get("output", "Task complete.")
        }
    except Exception as e:
        logging.error(f"ADK Runtime Error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)