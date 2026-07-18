from sqlalchemy.orm import Session
from sqlalchemy import select, func
from app.models.document import Document, UploadStatus
from app.repositories.base import BaseRepository
from typing import Optional, List

class DocumentRepository(BaseRepository[Document]):
    def __init__(self, db: Session):
        super().__init__(Document, db)
    
    def get_by_filename(self, stored_filename: str) -> Optional[Document]:
        stmt = select(Document).where(Document.stored_filename == stored_filename)
        return self.db.scalar(stmt)
    
    def get_all_with_filters(
        self, 
        skip: int = 0, 
        limit: int = 100,
        search: Optional[str] = None
    ) -> tuple[List[Document], int]:
        stmt = select(Document)
        
        if search:
            search_pattern = f"%{search}%"
            stmt = stmt.where(
                Document.original_filename.ilike(search_pattern)
            )
        
        total_stmt = select(func.count()).select_from(stmt.subquery())
        total = self.db.scalar(total_stmt) or 0
        
        stmt = stmt.order_by(Document.created_at.desc()).offset(skip).limit(limit)
        documents = list(self.db.scalars(stmt).all())
        
        return documents, total
    
    def update_status(self, document_id: int, status: UploadStatus) -> Optional[Document]:
        document = self.get(document_id)
        if document:
            document.upload_status = status
            self.db.commit()
            self.db.refresh(document)
        return document
