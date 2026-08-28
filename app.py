import asyncio
import time
from fastapi import FastAPI, BackgroundTasks, status
from pydantic import BaseModel
from typing import Dict, Any

app = FastAPI(
    title="Async Email Alert API",
    description="Native asynchronous alert system built with FastAPI"
)

class AlertSchema(BaseModel):
    email: str
    subject: str = "System Notification"
    message: str = "An event has been triggered."

async def send_email_in_background(email: str, subject: str, message: str):
    print(f"\n[BACKGROUND TASK] Starting email process for: {email}")
    await asyncio.sleep(5)
    timestamp = time.strftime("%H:%M:%S")
    print(f"[BACKGROUND TASK {timestamp}] Email successfully delivered to {email}!")

@app.get("/")
def root():
    return {"status": "Online", "service": "FastAPI Async Email Service"}

@app.post("/send-alert", status_code=status.HTTP_202_ACCEPTED)
async def trigger_alert(
    payload: AlertSchema, 
    background_tasks: BackgroundTasks
) -> Dict[str, Any]:
    background_tasks.add_task(
        send_email_in_background, 
        email=payload.email, 
        subject=payload.subject, 
        message=payload.message
    )
    return {
        "status": "Accepted",
        "message": "Email alert dispatched to background runner.",
        "recipient": payload.email
    }
