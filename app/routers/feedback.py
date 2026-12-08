from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models import Feedback, User

router = APIRouter(prefix="/api/feedback", tags=["Feedback"])


class FeedbackRequest(BaseModel):
    rating: int = Field(ge=1, le=5)
    message: str = Field(min_length=5, max_length=2000)


@router.post("", status_code=201)
def submit_feedback(payload: FeedbackRequest, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    item = Feedback(user_id=user.id, rating=payload.rating, message=payload.message.strip())
    db.add(item)
    db.commit()
    db.refresh(item)
    return {"id": item.id, "message": "Thank you for your feedback."}
