from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

class DocumentBase(BaseModel):
    original_filename: str
    file_type: str
    file_size: int

class DocumentCreate(DocumentBase):
    stored_filename: str
    storage_path: str
    upload_status: str

class DocumentResponse(DocumentBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    stored_filename: str
    storage_path: str
    upload_status: str
    created_at: datetime
    updated_at: datetime

class DocumentListResponse(BaseModel):
    documents: list[DocumentResponse]
    total: int
