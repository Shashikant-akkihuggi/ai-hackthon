import os
import uuid
from pathlib import Path
from datetime import datetime
from typing import Optional, List
from fastapi import UploadFile, HTTPException, status
from sqlalchemy.orm import Session

from app.models.document import Document, UploadStatus
from app.repositories.document import DocumentRepository
from app.core.config import settings
from app.core.logging import logger

class DocumentService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = DocumentRepository(db)
        self.upload_base_dir = Path(settings.UPLOAD_DIR)
    
    def _validate_file(self, file: UploadFile) -> None:
        if not file.filename:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Filename is required"
            )
        
        file_ext = Path(file.filename).suffix.lower()
        if file_ext not in settings.ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"File type {file_ext} not supported. Allowed: {', '.join(settings.ALLOWED_EXTENSIONS)}"
            )
    
    def _generate_storage_path(self, original_filename: str) -> tuple[str, str]:
        now = datetime.utcnow()
        year = now.strftime("%Y")
        month = now.strftime("%m")
        
        file_ext = Path(original_filename).suffix
        unique_id = uuid.uuid4().hex[:12]
        stored_filename = f"{unique_id}{file_ext}"
        
        storage_dir = self.upload_base_dir / "storage" / "uploads" / year / month
        storage_dir.mkdir(parents=True, exist_ok=True)
        
        storage_path = storage_dir / stored_filename
        relative_path = str(storage_path.relative_to(self.upload_base_dir))
        
        return stored_filename, relative_path
    
    async def upload_document(self, file: UploadFile) -> Document:
        self._validate_file(file)
        
        stored_filename, relative_path = self._generate_storage_path(file.filename)
        full_path = self.upload_base_dir / relative_path
        
        document = Document(
            original_filename=file.filename,
            stored_filename=stored_filename,
            file_type=Path(file.filename).suffix.lower(),
            file_size=0,
            storage_path=relative_path,
            upload_status=UploadStatus.UPLOADING
        )
        
        self.db.add(document)
        self.db.commit()
        self.db.refresh(document)
        
        try:
            file_size = 0
            with open(full_path, "wb") as f:
                while chunk := await file.read(1024 * 1024):  # 1MB chunks
                    file_size += len(chunk)
                    
                    if file_size > settings.MAX_UPLOAD_SIZE:
                        raise HTTPException(
                            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                            detail=f"File size exceeds maximum allowed size of {settings.MAX_UPLOAD_SIZE / (1024*1024)}MB"
                        )
                    
                    f.write(chunk)
            
            document.file_size = file_size
            document.upload_status = UploadStatus.UPLOADED
            self.db.commit()
            self.db.refresh(document)
            
            logger.info(f"Document uploaded successfully: {document.id} - {file.filename}")
            return document
            
        except HTTPException:
            document.upload_status = UploadStatus.FAILED
            self.db.commit()
            if full_path.exists():
                full_path.unlink()
            raise
            
        except Exception as e:
            document.upload_status = UploadStatus.FAILED
            self.db.commit()
            if full_path.exists():
                full_path.unlink()
            logger.error(f"Error uploading document: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to upload document"
            )
    
    def get_document(self, document_id: int) -> Optional[Document]:
        return self.repository.get(document_id)
    
    def list_documents(
        self, 
        skip: int = 0, 
        limit: int = 100,
        search: Optional[str] = None
    ) -> tuple[List[Document], int]:
        return self.repository.get_all_with_filters(skip, limit, search)
    
    def delete_document(self, document_id: int) -> bool:
        document = self.repository.get(document_id)
        if not document:
            return False
        
        file_path = self.upload_base_dir / document.storage_path
        if file_path.exists():
            try:
                file_path.unlink()
                logger.info(f"Deleted file: {file_path}")
            except Exception as e:
                logger.error(f"Error deleting file {file_path}: {str(e)}")
        
        return self.repository.delete(document_id)
