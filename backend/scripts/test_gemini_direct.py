#!/usr/bin/env python
"""Direct test of google.generativeai library"""
import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.config import settings

print(f"GEMINI_API_KEY present: {bool(settings.gemini_api_key)}")
print(f"LLM_MODEL: {settings.llm_model}")
print(f"LLM_PROVIDER: {settings.llm_provider}")

try:
    import google.generativeai as genai
    print("[OK] google.generativeai imported successfully")
except ImportError as e:
    print(f"[ERROR] Failed to import google.generativeai: {e}")
    sys.exit(1)

# Configure
try:
    genai.configure(api_key=settings.gemini_api_key)
    print("[OK] Gemini configured with API key")
except Exception as e:
    print(f"[ERROR] Failed to configure Gemini: {e}")
    sys.exit(1)

# Try to list models
try:
    models = genai.list_models()
    print(f"[OK] Available models: {[m.name for m in models]}")
except Exception as e:
    print(f"[ERROR] Failed to list models: {e}")

# Try a simple generate_content call
try:
    print(f"[INFO] Attempting to call model: {settings.llm_model}")
    model = genai.GenerativeModel(settings.llm_model)
    response = model.generate_content("Say hello in one sentence.")
    print(f"[OK] Response received:")
    print(response.text)
except Exception as e:
    print(f"[ERROR] Failed to generate content: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
