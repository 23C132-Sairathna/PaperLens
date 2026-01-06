"""Text processing utility for chunking and cleaning"""
import re
from typing import List


class TextProcessor:
    """Utility class for text processing and chunking"""
    
    @staticmethod
    def clean_text(text: str) -> str:
        """
        Clean extracted text
        
        Args:
            text: Raw text to clean
            
        Returns:
            Cleaned text
        """
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters but keep punctuation
        text = re.sub(r'[^\w\s\.\,\-\(\)\:\;\?\!]', '', text)
        
        # Fix common OCR errors
        text = text.replace('\x00', '')
        
        return text.strip()
    
    @staticmethod
    def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 100) -> List[str]:
        """
        Split text into overlapping chunks
        
        Args:
            text: Text to chunk
            chunk_size: Size of each chunk
            overlap: Overlap between chunks
            
        Returns:
            List of text chunks
        """
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]
            chunks.append(chunk)
            start = end - overlap
        
        return chunks
    
    @staticmethod
    def extract_sections(text: str) -> dict:
        """
        Try to extract common paper sections
        
        Args:
            text: Full paper text
            
        Returns:
            Dictionary with extracted sections
        """
        sections = {
            'abstract': '',
            'introduction': '',
            'methodology': '',
            'results': '',
            'conclusion': '',
            'references': ''
        }
        
        # Convert to lowercase for section detection
        text_lower = text.lower()
        
        # Define section patterns
        section_patterns = {
            'abstract': r'(?:abstract|summary)\s*:?\s*(.*?)(?:introduction|1\.|keywords)',
            'introduction': r'(?:introduction|1\.|background)\s*:?\s*(.*?)(?:methodology|method|2\.|related)',
            'methodology': r'(?:methodology|method|approach|3\.)\s*:?\s*(.*?)(?:results|experiment|4\.|evaluation)',
            'results': r'(?:results|experiment|findings|4\.)\s*:?\s*(.*?)(?:discussion|conclusion|5\.)',
            'conclusion': r'(?:conclusion|discussion|future)\s*:?\s*(.*?)(?:references|bibliography)',
            'references': r'(?:references|bibliography|works cited)\s*:?\s*(.*?)$'
        }
        
        # Extract sections using patterns
        for section_name, pattern in section_patterns.items():
            match = re.search(pattern, text_lower, re.DOTALL | re.IGNORECASE)
            if match:
                sections[section_name] = match.group(1).strip()
        
        return sections
    
    @staticmethod
    def summarize_text(text: str, max_sentences: int = 3) -> str:
        """
        Create a basic summary by extracting key sentences
        
        Args:
            text: Text to summarize
            max_sentences: Maximum number of sentences to include
            
        Returns:
            Summary text
        """
        # Split into sentences
        sentences = re.split(r'(?<=[.!?])\s+', text)
        
        # Take first sentences as summary
        summary = ' '.join(sentences[:max_sentences])
        
        return summary.strip()
