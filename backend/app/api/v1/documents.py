from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import Optional

from app.db.database import get_db
from app.services.document import DocumentService
from app.schemas.document import DocumentResponse, DocumentListResponse
from app.utils.response import success_response, error_response

router = APIRouter(prefix="/documents", tags=["documents"])

@router.post("/upload", response_model=dict)
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    service = DocumentService(db)
    document = await service.upload_document(file)
    
    return success_response(
        message="Document uploaded successfully",
        data=DocumentResponse.model_validate(document).model_dump()
    )

@router.get("", response_model=dict)
def list_documents(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    service = DocumentService(db)
    documents, total = service.list_documents(skip, limit, search)
    
    return success_response(
        message="Documents retrieved successfully",
        data={
            "documents": [DocumentResponse.model_validate(doc).model_dump() for doc in documents],
            "total": total,
            "skip": skip,
            "limit": limit
        }
    )

@router.get("/{document_id}", response_model=dict)
def get_document(
    document_id: int,
    db: Session = Depends(get_db)
):
    service = DocumentService(db)
    document = service.get_document(document_id)
    
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    
    return success_response(
        message="Document retrieved successfully",
        data=DocumentResponse.model_validate(document).model_dump()
    )

@router.delete("/{document_id}", response_model=dict)
def delete_document(
    document_id: int,
    db: Session = Depends(get_db)
):
    service = DocumentService(db)
    
    if not service.get_document(document_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    
    success = service.delete_document(document_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete document"
        )
    
    return success_response(
        message="Document deleted successfully",
        data={"id": document_id}
    )
