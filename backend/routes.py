from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def root():
    return {"message": "Personal Finance Dashboard API"}