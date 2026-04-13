from fastapi import APIRouter,UploadFile,BackgroundTasks
from app.services.ingestion import process_document

router = APIRouter()

@router.post("/upload")
async def upload_file(file:UploadFile,bg_tasks:BackgroundTasks):
    bg_tasks.add_task(process_document,file)
    return {"message":"File is being processed. You will be notified once it's ready."}
 