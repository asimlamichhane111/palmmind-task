from fastapi import APIRouter,UploadFile,File
import uuid
import os
from sqlalchemy.orm import Session

from app.database.db import get_db

from app.models.document import Document

from fastapi import Depends

from app.parser import (extract_text,extract_txt_text)
from app.chunking import recursive_chunking,sentence_chunking

from app.embeddings import get_embedding
from app.pinecone_store import upsert_vectors

router=APIRouter()

@router.post("/upload")
async def upload_document(file:UploadFile=File(...),chunk_strategy:str="recursive",db:Session=Depends(get_db)):
    os.makedirs("uploads",exist_ok=True)
    file_path=f"uploads/{file.filename}"
    content=await file.read()
    with open(file_path,"wb") as f:
        f.write(content)
    
    if file.filename.endswith(".pdf"):
        text=extract_text(file_path)
    else:
        text=extract_txt_text(file_path)
    
    if chunk_strategy=="recursive":
        chunks=recursive_chunking(text)
    else:
        chunks=sentence_chunking(text)
    
    vectors=[]
    for i,chunk in enumerate(chunks):
        embedding=get_embedding(chunk)
        vectors.append({
            "id":str(uuid.uuid4()),
            "values":embedding,
            "metadata":{
                "text":chunk,
                "file":file.filename,
                "chunk_id":i
            }
        })
    upsert_vectors(vectors)
    document=Document(filename=file.filename,chunk_strategy=chunk_strategy)
    db.add(document)
    db.commit()

    return{
        "message":"Document uploaded sucessfully",
        "chunks_created":len(chunks),
        "chunk_strategy":chunk_strategy
    }