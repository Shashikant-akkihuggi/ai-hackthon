from sqlalchemy import Column, String, Integer, Enum, Text, Float
import enum
from app.models.base import BaseModel

class UploadStatus(str, enum.Enum):
    UPLOADING = "UPLOADING"
    UPLOADED = "UPLOADED"
    PROCESSING = "PROCESSING"
    PROCESSED = "PROCESSED"
    FAILED = "FAILED"

class Document(BaseModel):
    __tablename__ = "documents"
    
    original_filename = Column(String, nullable=False)
    stored_filename = Column(String, nullable=False, unique=True)
    file_type = Column(String, nullable=False)
    file_size = Column(Integer, nullable=False)
    storage_path = Column(String, nullable=False)
    upload_status = Column(Enum(UploadStatus), default=UploadStatus.UPLOADING, nullable=False)
    
    # Processing metadata
    extracted_text = Column(Text, nullable=True)
    chunk_count = Column(Integer, default=0)
    embedding_model = Column(String, nullable=True)
    embedding_dimension = Column(Integer, nullable=True)
    processing_time = Column(Float, nullable=True)
    error_message = Column(Text, nullable=True)
