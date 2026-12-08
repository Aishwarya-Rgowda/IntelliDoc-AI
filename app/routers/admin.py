from datetime import datetime, timedelta, timezone
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.config import ADMIN_EMAILS
from app.database import get_db
from app.dependencies import get_current_user
from app.models import Document, Feedback, User

router = APIRouter(prefix="/api/admin", tags=["Admin"])


def require_admin(user: User = Depends(get_current_user)) -> User:
    if user.email.lower() not in ADMIN_EMAILS:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Administrator access is required")
    return user


@router.get("/dashboard")
def dashboard(admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    now = datetime.now(timezone.utc)
    month_ago = now - timedelta(days=30)
    user_count = db.query(func.count(User.id)).scalar() or 0
    new_users = db.query(func.count(User.id)).filter(User.created_at >= month_ago).scalar() or 0
    document_count = db.query(func.count(Document.id)).scalar() or 0
    feedback_count = db.query(func.count(Feedback.id)).scalar() or 0
    average_rating = db.query(func.avg(Feedback.rating)).scalar()
    return {
        "admin": admin.email,
        "total_users": user_count,
        "new_users_30_days": new_users,
        "total_documents": document_count,
        "total_feedback": feedback_count,
        "average_rating": round(float(average_rating), 2) if average_rating is not None else None,
    }


@router.get("/users")
def users(admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    rows = db.query(User).order_by(User.created_at.desc()).limit(500).all()
    return [{"id": u.id, "full_name": u.full_name, "email": u.email, "registered_at": u.created_at} for u in rows]


@router.get("/feedback")
def feedback_list(admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    rows = db.query(Feedback, User).join(User, User.id == Feedback.user_id).order_by(Feedback.created_at.desc()).limit(500).all()
    return [{
        "id": item.id, "rating": item.rating, "message": item.message,
        "submitted_at": item.created_at, "user_name": user.full_name, "user_email": user.email
    } for item, user in rows]
