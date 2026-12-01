from fastapi import FastAPI, Request,  Header, HTTPException
from prometheus_fastapi_instrumentator import Instrumentator
from pydantic import BaseModel, Field
from typing import Literal
from datetime import datetime
import os
import hashlib
import hmac

app = FastAPI(title="Person API")
Instrumentator().instrument(app).expose(app, endpoint="/metrics")
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")

class Person(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    age: int = Field(..., gt=0, lt=150)
    gender: Literal["Male", "Female", "Other"]


@app.post("/api/person")
async def create_person(person: Person):

   # Accepts name, age, and gender.
    return {
        "message": "Person data received successfully",
        "data": person.model_dump()
    }


@app.post("/webhook")
async def webhook(request: Request, x_signature: str = Header(None)):
  # 1. Read raw request body first
  body = await request.body()

  # 2. Validate HMAC Signature (Covers both security and authenticity)
  if not WEBHOOK_SECRET:
    raise HTTPException(
        status_code=500, detail="Server configuration error: Missing Secret"
    )

  if not x_signature:
    raise HTTPException(
        status_code=401, detail="Unauthorized - Missing Signature"
    )

  calculated_signature = hmac.new(
      WEBHOOK_SECRET.encode(), body, hashlib.sha256
  ).hexdigest()

  if not hmac.compare_digest(x_signature, calculated_signature):
    raise HTTPException(status_code=401, detail="Unauthorized - Invalid Signature")

  # 3. Log the verified request
  with open("webhook.log", "a") as f:
    f.write(
        f"\n[{datetime.now()}]\n"
        f"Headers: {dict(request.headers)}\n"
        f"Body: {body.decode()}\n"
    )

  return {"status": "ok"}

@app.get("/")
async def health_check():
    return {"status": "running"}
