from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.conversational_chat import chat
from app.booking_extractor import extract_booking_info
from app.booking_service import save_booking
from app.database.db import get_db

router = APIRouter()


class ChatRequest(BaseModel):
    session_id: str
    question: str


class ChatResponse(BaseModel):
    answer: str


@router.post("/chat", response_model=ChatResponse)
def chat_endpoint(
    payload: ChatRequest,
    db: Session = Depends(get_db)
):

    # Check if user is trying to book interview
    booking_data = extract_booking_info(
        payload.question
    )

    if booking_data.get("is_booking"):

        save_booking(
            db,
            booking_data
        )

    response = chat(
        payload.session_id,
        payload.question
    )

    return ChatResponse(
        answer=response
    )