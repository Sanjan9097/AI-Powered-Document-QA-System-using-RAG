from fastapi import APIRouter,Request
from app.models.schemas import QueryRequest
from app.services.rag_pipeline import answer_query
from slowapi import Limiter
from slowapi.util import get_remote_address

# THIS IS IMPORTANT 👇
router = APIRouter()

limiter = Limiter(key_func=get_remote_address)

@router.post("/ask")
@limiter.limit("5/minute")
async def ask_question(request:Request,body:QueryRequest):
    answer = answer_query(body.question)
    return {"answer": answer}