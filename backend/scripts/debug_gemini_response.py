#!/usr/bin/env python
"""Debug Gemini response for paper analysis"""
import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.config import settings
import google.generativeai as genai
import json

genai.configure(api_key=settings.gemini_api_key)
model = genai.GenerativeModel(settings.llm_model)

sample_paper = """
This paper introduces MM-CrowdNet, a multi-modal deep learning framework designed for sentiment-aware crowd management, 
particularly crucial for high-density events like Hajj. It addresses the limitation of traditional video-based systems that 
lack real-time public opinion. MM-CrowdNet integrates CNN-LSTM for analyzing crowd density and motion from video with a 
Transformer-based architecture for social media sentiment analysis.
""".strip()

prompt = f"""
Analyze the following research paper and provide a structured JSON response with these fields:
- abstract: A concise summary of the paper
- problem_statement: What problem does the paper address?
- methodology: How did they conduct the research?
- results_findings: What were the main results?
- key_contributions: List of main contributions (as array)
- limitations: List of limitations or future work (as array)
- novelty_assessment: How novel is this work?
- simplified_explanation: Explain in simple terms (intermediate level)

Paper text:
{sample_paper}

Respond in valid JSON format only, no additional text. Make sure limitations field is a proper array with actual limitations.
"""

print("[DEBUG] Sending request to Gemini...")
result = model.generate_content(
    prompt,
    generation_config={
        "temperature": 0.7,
        "max_output_tokens": 3000,  # Increased from 2000
        "top_p": 1.0
    }
)

print("[DEBUG] Raw response:")
print(result.text)
print("\n[DEBUG] Attempting to parse as JSON:")
try:
    response_text = result.text.strip()
    # Strip markdown code blocks if present
    if response_text.startswith('```'):
        response_text = response_text.split('```')[1]
        if response_text.startswith('json'):
            response_text = response_text[4:]
        response_text = response_text.strip()
    
    parsed = json.loads(response_text)
    print(json.dumps(parsed, indent=2))
    print(f"\n[DEBUG] Limitations field: {parsed.get('limitations')}")
except json.JSONDecodeError as e:
    print(f"[ERROR] Failed to parse JSON: {e}")
