import pytest
from pydantic import ValidationError

from app.routers.feedback import FeedbackRequest


def test_feedback_accepts_trimmed_message():
    payload = FeedbackRequest(rating=5, message="  Helpful and clear  ")
    assert payload.message == "Helpful and clear"


@pytest.mark.parametrize("message", ["", "    ", "abcd", "  x  "])
def test_feedback_rejects_blank_or_too_short_message(message):
    with pytest.raises(ValidationError):
        FeedbackRequest(rating=5, message=message)


@pytest.mark.parametrize("rating", [0, 6, -1])
def test_feedback_rejects_rating_out_of_range(rating):
    with pytest.raises(ValidationError):
        FeedbackRequest(rating=rating, message="Useful feedback")
