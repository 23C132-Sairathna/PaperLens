"""Routes for paper upload and analysis"""
from fastapi import APIRouter, UploadFile, File, HTTPException, BackgroundTasks, Query, Body
from fastapi.responses import JSONResponse, FileResponse, Response
from app.models.paper import UploadResponse, AnalysisResponse, PaperSummary
from app.services.paper_analyzer import PaperAnalyzer
from app.config import settings
import os
import shutil
from pathlib import Path
import json
from io import BytesIO
import tempfile
from datetime import datetime

try:
    from fpdf import FPDF
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False


router = APIRouter(prefix="/api/paper", tags=["paper"])
paper_analyzer = PaperAnalyzer()


@router.post("/upload", response_model=UploadResponse)
async def upload_paper(file: UploadFile = File(...)):
    """
    Upload a PDF research paper
    
    Args:
        file: PDF file to upload
        
    Returns:
        Upload status and file information
    """
    try:
        # Validate file type
        if not file.filename.endswith('.pdf'):
            raise HTTPException(status_code=400, detail="Only PDF files are allowed")
        
        # Validate file size
        contents = await file.read()
        if len(contents) > settings.max_file_size:
            raise HTTPException(status_code=413, detail="File size exceeds maximum limit")
        
        # Create upload directory if not exists
        os.makedirs(settings.upload_folder, exist_ok=True)
        
        # Save file
        file_path = os.path.join(settings.upload_folder, file.filename)
        with open(file_path, "wb") as f:
            f.write(contents)
        
        return UploadResponse(
            status="success",
            message="File uploaded successfully",
            file_path=file_path,
            file_size=len(contents)
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")


@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_paper(file_path: str, explanation_level: str = "intermediate"):
    """
    Analyze an uploaded paper
    
    Args:
        file_path: Path to PDF file
        explanation_level: Level of explanation - beginner, intermediate, advanced
        
    Returns:
        Analysis results
    """
    try:
        # Validate file exists
        if not os.path.exists(file_path):
            raise HTTPException(status_code=404, detail="File not found")
        
        # Run analysis
        result = paper_analyzer.analyze(file_path, explanation_level)
        
        if result["status"] == "error":
            raise HTTPException(status_code=500, detail=result.get("error", "Analysis failed"))
        
        return AnalysisResponse(
            status=result["status"],
            message=result["message"],
            data=PaperSummary(**result["data"]),
            processing_time=result["processing_time"]
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@router.post("/upload-and-analyze")
async def upload_and_analyze(
    file: UploadFile = File(...),
    explanation_level: str = "intermediate"
):
    """
    Upload and immediately analyze a paper
    
    Args:
        file: PDF file to upload
        explanation_level: Level of explanation
        
    Returns:
        Analysis results
    """
    try:
        # Validate file type
        if not file.filename.endswith('.pdf'):
            raise HTTPException(status_code=400, detail="Only PDF files are allowed")
        
        # Validate file size
        contents = await file.read()
        if len(contents) > settings.max_file_size:
            raise HTTPException(status_code=413, detail="File size exceeds maximum limit")
        
        # Create upload directory if not exists
        os.makedirs(settings.upload_folder, exist_ok=True)
        
        # Save file
        file_path = os.path.join(settings.upload_folder, file.filename)
        with open(file_path, "wb") as f:
            f.write(contents)
        
        # Analyze
        result = paper_analyzer.analyze(file_path, explanation_level)
        
        if result["status"] == "error":
            # Log the error detail so we can see it in the server console
            print(f"Upload-and-analyze error: {result.get('error')}")
            raise HTTPException(status_code=500, detail=result.get("error", "Analysis failed"))
        
        return AnalysisResponse(
            status=result["status"],
            message=result["message"],
            data=PaperSummary(**result["data"]),
            processing_time=result["processing_time"]
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload and analysis failed: {str(e)}")


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "message": "PaperLens API is running"
    }


@router.post("/export-txt")
def export_txt(request_body: dict = Body(...)):
    """Export analysis results as plain text"""
    try:
        data = request_body.get("data", {})
        
        # Build text content
        text_content = "PAPER ANALYSIS REPORT\n"
        text_content += "=" * 50 + "\n\n"
        
        # Title
        if "title" in data and data["title"]:
            text_content += f"TITLE: {data['title']}\n\n"
        
        sections = [
            ("Abstract", "abstract"),
            ("Problem Statement", "problem_statement"),
            ("Methodology", "methodology"),
            ("Novelty", "novelty"),
        ]
        
        for title, key in sections:
            if key in data and data[key]:
                text_content += f"{title}\n"
                text_content += "-" * len(title) + "\n"
                text_content += str(data[key]) + "\n\n"
        
        if "limitations" in data and data["limitations"]:
            text_content += "Limitations\n"
            text_content += "-" * 11 + "\n"
            if isinstance(data["limitations"], list):
                for limit in data["limitations"]:
                    text_content += f"• {limit}\n"
            else:
                text_content += str(data["limitations"]) + "\n"
            text_content += "\n"
        
        if "references" in data and data["references"]:
            text_content += "References\n"
            text_content += "-" * 10 + "\n"
            if isinstance(data["references"], list):
                for ref in data["references"]:
                    text_content += f"{ref}\n"
            else:
                text_content += str(data["references"]) + "\n"
            text_content += "\n"
        
        # Create temp file
        temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix=".txt", encoding='utf-8')
        temp_path = temp_file.name
        temp_file.write(text_content)
        temp_file.close()
        
        return FileResponse(
            path=temp_path,
            media_type="text/plain",
            filename="analysis_report.txt"
        )
    except Exception as e:
        print(f"[TXT Export] ERROR: {e}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/export-pdf")
def export_pdf(request_body: dict = Body(...)):
    """Export analysis results as PDF"""
    if not PDF_AVAILABLE:
        raise HTTPException(status_code=500, detail="FPDF library not installed")
    
    try:
        print("[PDF Export] Starting PDF generation...")
        data = request_body.get("data", {})

        # Helper function to safely write multi-line text
        def safe_multicell(pdf_obj, text, max_chars_per_line=90):
            # Convert to string and handle Unicode characters
            text = str(text)
            # Replace common Unicode characters with ASCII equivalents
            replacements = {
                '–': '-',   # en-dash
                '—': '-',   # em-dash
                ''': "'",   # left single quote
                ''': "'",   # right single quote
                '"': '"',   # left double quote
                '"': '"',   # right double quote
                '…': '...',  # ellipsis
                '•': '*',   # bullet
                '°': ' degrees',
                '±': '+/-',
                '×': 'x',
                '÷': '/',
            }
            for unicode_char, ascii_char in replacements.items():
                text = text.replace(unicode_char, ascii_char)
            # Replace any remaining non-ASCII printable characters
            text = ''.join(c if (c.isprintable() and ord(c) < 128) else '?' for c in text)
            for line in text.split("\n"):
                while len(line) > 0:
                    chunk = line[:max_chars_per_line]
                    pdf_obj.multi_cell(0, 6, chunk, ln=True)
                    line = line[max_chars_per_line:]

        # Create PDF
        pdf = FPDF()
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.add_page()

        print("[PDF Export] Adding title...")
        # Header with paper title
        paper_title = data.get("title", "Untitled Paper")
        pdf.set_font("Arial", "B", 18)
        pdf.set_text_color(25, 25, 112)  # Midnight blue
        safe_multicell(pdf, f"{paper_title} - Literature Review")
        pdf.set_text_color(0, 0, 0)  # Reset to black
        pdf.ln(8)

        print("[PDF Export] Adding sections...")
        sections = [
            ("Abstract", "abstract", (70, 130, 180)),  # Steel blue
            ("Problem Statement", "problem_statement", (220, 20, 60)),  # Crimson
            ("Methodology", "methodology", (46, 139, 87)),  # Sea green
            ("Novelty", "novelty", (255, 140, 0)),  # Dark orange
        ]

        for title, key, color in sections:
            if key in data and data[key]:
                print(f"[PDF Export] Adding {title}...")
                # Colored heading with background
                pdf.set_fill_color(245, 245, 245)  # Light gray background
                pdf.set_font("Arial", "B", 13)
                pdf.set_text_color(*color)  # Use section color
                pdf.multi_cell(0, 8, title, ln=True, fill=True)
                pdf.set_text_color(0, 0, 0)  # Reset to black
                pdf.set_font("Arial", size=11)
                safe_multicell(pdf, data[key])
                pdf.ln(3)

        if "limitations" in data and data["limitations"]:
            print("[PDF Export] Adding limitations...")
            pdf.set_fill_color(245, 245, 245)
            pdf.set_font("Arial", "B", 13)
            pdf.set_text_color(178, 34, 34)  # Firebrick
            pdf.multi_cell(0, 8, "Limitations", ln=True, fill=True)
            pdf.set_text_color(0, 0, 0)
            pdf.set_font("Arial", size=11)
            if isinstance(data["limitations"], list):
                for limit in data["limitations"]:
                    safe_multicell(pdf, f"* {limit}")
            else:
                safe_multicell(pdf, data["limitations"])
            pdf.ln(3)

        if "references" in data and data["references"]:
            print("[PDF Export] Adding references...")
            pdf.set_fill_color(245, 245, 245)
            pdf.set_font("Arial", "B", 13)
            pdf.set_text_color(72, 61, 139)  # Dark slate blue
            pdf.multi_cell(0, 8, "References", ln=True, fill=True)
            pdf.set_text_color(0, 0, 0)
            pdf.set_font("Arial", size=10)
            if isinstance(data["references"], list):
                for ref in data["references"]:
                    safe_multicell(pdf, ref)
            else:
                safe_multicell(pdf, data["references"])
            pdf.ln(3)

        print("[PDF Export] Saving PDF to temp file...")
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
        temp_path = temp_file.name
        temp_file.close()

        pdf.output(temp_path)
        print(f"[PDF Export] PDF saved to {temp_path}")

        return FileResponse(
            path=temp_path,
            media_type="application/pdf",
            filename="analysis_report.pdf"
        )
    except Exception as e:
        print(f"[PDF Export] ERROR: {e}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
