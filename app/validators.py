# validators/reviews.py

from fastapi import HTTPException

def validate_grade(grade: int):
    if not (1 <= grade <= 5):
        raise HTTPException(
            status_code=422,
            detail="Grade must be between 1 and 5"
        )

def validate_user_as_author_or_admin(data, user):

    if data.user_id != user.id and user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="You do not have permission to delete this review"
        )