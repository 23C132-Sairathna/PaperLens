"""PDF text extraction utility"""
import pdfplumber
from typing import List, Tuple


class PDFExtractor:
    """Utility class for extracting text from PDF files"""
    
    @staticmethod
    def extract_text_pymupdf(file_path: str) -> str:
        """
        Extract text from PDF using PyMuPDF
        
        Args:
            file_path: Path to PDF file
            
        Returns:
            Extracted text content
        """
        text = ""
        try:
            try:
                import fitz  # PyMuPDF
            except Exception as e:
                raise Exception(f"PyMuPDF not available: {e}")
            doc = fitz.open(file_path)
            for page_num in range(len(doc)):
                page = doc[page_num]
                text += page.get_text()
                text += "\n--- Page Break ---\n"
            doc.close()
        except Exception as e:
            raise Exception(f"Error extracting text with PyMuPDF: {str(e)}")

        return text
    
    @staticmethod
    def extract_text_pdfplumber(file_path: str) -> str:
        """
        Extract text from PDF using pdfplumber
        
        Args:
            file_path: Path to PDF file
            
        Returns:
            Extracted text content
        """
        text = ""
        try:
            with pdfplumber.open(file_path) as pdf:
                for page_num, page in enumerate(pdf.pages):
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text
                    text += "\n--- Page Break ---\n"
        except Exception as e:
            raise Exception(f"Error extracting text with pdfplumber: {str(e)}")
        
        return text
    
    @staticmethod
    def extract_text(file_path: str, method: str = "pymupdf") -> str:
        """
        Extract text from PDF file
        
        Args:
            file_path: Path to PDF file
            method: Extraction method - 'pymupdf' or 'pdfplumber'
            
        Returns:
            Extracted text content
        """
        # Try requested method first; if PyMuPDF is unavailable, fall back to pdfplumber
        if method == "pdfplumber":
            return PDFExtractor.extract_text_pdfplumber(file_path)
        try:
            return PDFExtractor.extract_text_pymupdf(file_path)
        except Exception:
            # Fallback to pdfplumber when PyMuPDF is missing or fails
            return PDFExtractor.extract_text_pdfplumber(file_path)
    
    @staticmethod
    def extract_metadata(file_path: str) -> dict:
        """
        Extract metadata from PDF
        
        Args:
            file_path: Path to PDF file
            
        Returns:
            Dictionary containing metadata
        """
        metadata = {}
        try:
            try:
                import fitz
            except Exception:
                return metadata
            doc = fitz.open(file_path)
            metadata = doc.metadata
            metadata['page_count'] = len(doc)
            doc.close()
        except Exception as e:
            print(f"Error extracting metadata: {str(e)}")
        
        return metadata
