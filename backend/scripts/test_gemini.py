"""Simple test harness for Gemini integration"""
import os
import json
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.services.llm_service import LLMService
from app.config import settings

def main():
    print('GEMINI API KEY present:', bool(settings.gemini_api_key))
    svc = LLMService()
    sample = 'This is a short test of the Gemini integration. Provide a one-sentence summary.'
    try:
        result = svc.generate_summary(sample)
        print('RESULT:')
        print(result)
    except Exception as e:
        print('ERROR:', e)

if __name__ == '__main__':
    main()
