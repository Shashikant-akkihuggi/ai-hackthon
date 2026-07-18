import fitz  # PyMuPDF
import pdfplumber
from docx import Document as DocxDocument
from openpyxl import load_workbook
from PIL import Image
import pytesseract
from pathlib import Path
from typing import Optional
from app.core.logging import logger

class TextExtractionService:
    
    @staticmethod
    def extract_from_pdf(file_path: Path) -> str:
        """Extract text from PDF using PyMuPDF first, fallback to pdfplumber"""
        text = ""
        
        try:
            # Try PyMuPDF first
            with fitz.open(file_path) as doc:
                for page in doc:
                    text += page.get_text()
            
            if text.strip():
                logger.info(f"Extracted text from PDF using PyMuPDF: {file_path.name}")
                return text
        except Exception as e:
            logger.warning(f"PyMuPDF extraction failed, trying pdfplumber: {str(e)}")
        
        try:
            # Fallback to pdfplumber
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
            
            if text.strip():
                logger.info(f"Extracted text from PDF using pdfplumber: {file_path.name}")
                return text
        except Exception as e:
            logger.error(f"pdfplumber extraction failed: {str(e)}")
        
        return text
    
    @staticmethod
    def extract_from_docx(file_path: Path) -> str:
        """Extract text from DOCX"""
        try:
            doc = DocxDocument(file_path)
            text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
            logger.info(f"Extracted text from DOCX: {file_path.name}")
            return text
        except Exception as e:
            logger.error(f"DOCX extraction failed: {str(e)}")
            return ""
    
    @staticmethod
    def extract_from_xlsx(file_path: Path) -> str:
        """Extract text from XLSX"""
        try:
            wb = load_workbook(file_path, data_only=True)
            text = ""
            
            for sheet_name in wb.sheetnames:
                sheet = wb[sheet_name]
                text += f"\n=== Sheet: {sheet_name} ===\n"
                
                for row in sheet.iter_rows(values_only=True):
                    row_text = " | ".join([str(cell) if cell is not None else "" for cell in row])
                    if row_text.strip():
                        text += row_text + "\n"
            
            logger.info(f"Extracted text from XLSX: {file_path.name}")
            return text
        except Exception as e:
            logger.error(f"XLSX extraction failed: {str(e)}")
            return ""
    
    @staticmethod
    def extract_from_image(file_path: Path) -> str:
        """Extract text from image using OCR"""
        try:
            image = Image.open(file_path)
            text = pytesseract.image_to_string(image)
            logger.info(f"Extracted text from image using OCR: {file_path.name}")
            return text
        except Exception as e:
            logger.error(f"OCR extraction failed: {str(e)}")
            return ""
    
    @staticmethod
    def extract_text(file_path: Path, file_type: str) -> str:
        """Extract text based on file type"""
        file_type = file_type.lower()
        
        if file_type == ".pdf":
            text = TextExtractionService.extract_from_pdf(file_path)
            # If PDF text extraction fails or returns empty, try OCR
            if not text.strip():
                logger.info(f"PDF appears to be scanned, attempting OCR: {file_path.name}")
                # Convert PDF to images and OCR (simplified - just try OCR on first approach)
                text = TextExtractionService.extract_from_image(file_path)
            return text
        
        elif file_type == ".docx":
            return TextExtractionService.extract_from_docx(file_path)
        
        elif file_type == ".xlsx":
            return TextExtractionService.extract_from_xlsx(file_path)
        
        elif file_type in [".png", ".jpg", ".jpeg"]:
            return TextExtractionService.extract_from_image(file_path)
        
        else:
            logger.warning(f"Unsupported file type for text extraction: {file_type}")
            return ""
