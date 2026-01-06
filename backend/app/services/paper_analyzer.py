"""Main service for paper analysis orchestration"""
import time
import os
from app.utils.pdf_extractor import PDFExtractor
from app.utils.text_processor import TextProcessor
from app.services.llm_service import LLMService
from app.models.paper import PaperSummary


class PaperAnalyzer:
    """Service to orchestrate paper analysis workflow"""
    
    def __init__(self):
        """Initialize components"""
        self.pdf_extractor = PDFExtractor()
        self.text_processor = TextProcessor()
        self.llm_service = LLMService()
    
    def analyze(self, file_path: str, explanation_level: str = "intermediate") -> dict:
        """
        Complete paper analysis workflow
        
        Args:
            file_path: Path to PDF file
            explanation_level: Explanation level for simplified explanation
            
        Returns:
            Analysis results
        """
        start_time = time.time()
        
        try:
            # Step 1: Extract text from PDF
            print("Extracting text from PDF...")
            raw_text = self.pdf_extractor.extract_text(file_path)
            
            if not raw_text or len(raw_text.strip()) < 100:
                raise ValueError("Could not extract sufficient text from PDF")
            
            # Step 2: Clean text
            print("Cleaning text...")
            cleaned_text = self.text_processor.clean_text(raw_text)
            
            # Step 3: Extract sections
            print("Extracting sections...")
            sections = self.text_processor.extract_sections(raw_text)
            
            # Step 4: Analyze with LLM
            print("Analyzing with AI...")
            analysis_result = self.llm_service.analyze_paper(cleaned_text, explanation_level)
            
            # Step 5: Extract references
            print("Extracting references...")
            references = self.llm_service.extract_references(raw_text)
            
            # Step 6: Compile results
            processing_time = time.time() - start_time
            
            # Fallbacks: if LLM missed a field, try from extracted sections
            title = analysis_result.get("title") or sections.get("title") or "Unknown Title"
            abstract = analysis_result.get("abstract") or sections.get("abstract", "")
            problem = analysis_result.get("problem_statement") or sections.get("problem", "")
            methodology = analysis_result.get("methodology") or sections.get("methodology", "")
            novelty = analysis_result.get("novelty", "")
            limitations = analysis_result.get("limitations", [])
            if limitations is None:
                limitations = []
            if not isinstance(limitations, list):
                limitations = [str(limitations)] if limitations else []

            result = {
                "status": "success",
                "message": "Paper analyzed successfully",
                "data": {
                    "title": title,
                    "abstract": abstract,
                    "problem_statement": problem,
                    "methodology": methodology,
                    "novelty": novelty,
                    "limitations": limitations,
                    "references": references
                },
                "processing_time": round(processing_time, 2)
            }
            
            return result
            
        except Exception as e:
            processing_time = time.time() - start_time
            # Log the error for debugging
            print(f"Analysis error: {e}")
            return {
                "status": "error",
                "message": "Failed to analyze paper",
                "error": str(e),
                "processing_time": round(processing_time, 2)
            }
