"""LLM service for AI-powered analysis"""
import requests
from typing import Optional, List
from app.config import settings
import json

# Defer genai import to avoid blocking at app startup
GENAI_AVAILABLE = False
genai = None

def _init_genai():
    """Lazy initialize genai module"""
    global GENAI_AVAILABLE, genai
    if GENAI_AVAILABLE or genai is not None:
        return
    try:
        import google.generativeai as genai_module
        genai = genai_module
        GENAI_AVAILABLE = True
        print("google.generativeai imported successfully")
    except ImportError as e:
        GENAI_AVAILABLE = False
        print(f"Failed to import google.generativeai: {e}")
    except Exception as e:
        GENAI_AVAILABLE = False
        print(f"Unexpected error importing google.generativeai: {e}")


class LLMService:
    """Service for interacting with LLM APIs (OpenAI, Google Gemini, or Ollama)"""
    
    def __init__(self):
        """Initialize LLM service with API keys"""
        if settings.openai_api_key:
            openai.api_key = settings.openai_api_key
        self.model = settings.llm_model
        self.provider = settings.llm_provider
        self.ollama_url = settings.ollama_api_url
        
        # Debug: print config to verify API key is loaded
        print(f"LLM Service initialized: provider={self.provider}, model={self.model}")
        print(f"Gemini API key loaded: {bool(settings.gemini_api_key)}")
        if settings.gemini_api_key:
            print(f"Gemini API key (first 10 chars): {settings.gemini_api_key[:10]}...")
    
    def analyze_paper(self, text: str, explanation_level: str = "intermediate") -> dict:
        """
        Analyze paper using LLM
        
        Args:
            text: Paper text to analyze
            explanation_level: Level of explanation - beginner, intermediate, advanced
            
        Returns:
            Dictionary with analysis results
        """
        try:
            # Limit text length for API (increase a bit for better context)
            text_limited = text[:12000]
            
            prompt = self._create_analysis_prompt(text_limited, explanation_level)
            
            # Choose provider
            if self.provider == "ollama":
                response_text = self._analyze_with_ollama(prompt)
            elif self.provider == "gemini":
                response_text = self._analyze_with_gemini(prompt)
            else:  # openai
                try:
                    import openai
                    openai.api_key = settings.openai_api_key
                    response = openai.ChatCompletion.create(
                        model=self.model,
                        messages=[
                            {"role": "system", "content": "You are an expert academic paper analyzer. Provide structured analysis in JSON format."},
                            {"role": "user", "content": prompt}
                        ],
                        temperature=0.7,
                        max_tokens=2000
                    )
                    response_text = response.choices[0].message.content
                except ImportError:
                    raise Exception("OpenAI library not installed. Install openai package.")
                except Exception as e:
                    raise Exception(f"Error with OpenAI API: {str(e)}")
            
            # Try to parse JSON response
            try:
                # Strip markdown code blocks if present
                response_text = response_text.strip()
                if response_text.startswith('```'):
                    response_text = response_text.split('```')[1]
                    if response_text.startswith('json'):
                        response_text = response_text[4:]
                    response_text = response_text.strip()
                result = json.loads(response_text)
            except json.JSONDecodeError:
                # Fallback: try to extract key fields heuristically
                result = {
                    "title": self._extract_from_response(response_text, "title"),
                    "abstract": self._extract_from_response(response_text, "abstract"),
                    "problem_statement": self._extract_from_response(response_text, "problem"),
                    "methodology": self._extract_from_response(response_text, "method"),
                    "novelty": self._extract_from_response(response_text, "novelty"),
                    "limitations": [self._extract_from_response(response_text, "limitation")],
                    "references": []
                }

            # Normalize defaults
            result.setdefault("title", "Unknown Title")
            result.setdefault("abstract", "")
            result.setdefault("problem_statement", "")
            result.setdefault("methodology", "")
            result.setdefault("novelty", "")
            result.setdefault("limitations", [])
            result.setdefault("references", [])
            return result
            
        except Exception as e:
            raise Exception(f"Error analyzing paper with LLM: {str(e)}")
    
    def _create_analysis_prompt(self, text: str, explanation_level: str) -> str:
        """
        Create prompt for paper analysis
        
        Args:
            text: Paper text
            explanation_level: Explanation level
            
        Returns:
            Formatted prompt
        """
        prompt = f"""
    You are an expert academic paper analyzer. Read the paper and RETURN ONLY JSON. Extract or infer these fields even if the paper does not explicitly label them:

    1. title: Full paper title (as appears in the document; if missing, infer the best concise title from context).
    2. abstract: The abstract text; if no explicit abstract, infer a concise summary (≤120 words) of the paper's purpose and outcomes.
    3. problem_statement: The core research problem/question; infer from context if not labeled.
    4. methodology: The methods/approach/experiments; infer from context if not labeled; keep concise (≤120 words).
    5. novelty: What is new or unique about this work; concise (≤60 words).
    6. limitations: Array of limitations/future work items; infer from discussion; if none stated, provide an empty array.
    7. references: Array of references (full strings), max 20; extract if present, else return an empty array.

    RULES:
    - Keep each field focused and non-duplicative. Do not repeat the abstract in other fields.
    - If information is insufficient, return an empty string for that field (or empty array for lists).
    - Output valid JSON only, no markdown, no code fences, no commentary.

    JSON schema:
    {{
      "title": string,
      "abstract": string,
      "problem_statement": string,
      "methodology": string,
      "novelty": string,
      "limitations": [string, ...],
      "references": [string, ...]
    }}

    Paper text:
    {text}
    """
        return prompt
    
    def _extract_from_response(self, response: str, keyword: str) -> str:
        """
        Extract information from response text
        
        Args:
            response: Response text
            keyword: Keyword to search for
            
        Returns:
            Extracted text
        """
        # Simple extraction - in production, use more sophisticated parsing
        lines = response.split('\n')
        for i, line in enumerate(lines):
            if keyword.lower() in line.lower():
                # Return the next few lines
                return ' '.join(lines[i:min(i+3, len(lines))])
        return ""
    
    def _analyze_with_gemini(self, prompt: str) -> str:
        """
        Analyze using Google Gemini API
        
        Args:
            prompt: Analysis prompt
            
        Returns:
            Response text from Gemini
        """
        # Lazy-initialize genai
        _init_genai()
        
        print(f"DEBUG: GENAI_AVAILABLE={GENAI_AVAILABLE}, settings.gemini_api_key={bool(settings.gemini_api_key)}")
        
        # Prefer real Gemini responses; fall back to mock only on failure.
        if not GENAI_AVAILABLE or not settings.gemini_api_key:
            print("Gemini not available or no API key - using mock")
            return self._get_mock_response()

        try:
            genai.configure(api_key=settings.gemini_api_key)
            
            print(f"Calling Gemini API with model: {self.model}")
            # Use GenerativeModel interface directly
            model = genai.GenerativeModel(self.model)
            result = model.generate_content(
                prompt,
                generation_config={"temperature": 0.7, "max_output_tokens": 3000}
            )
            
            print(f"Gemini API response received, length: {len(result.text) if hasattr(result, 'text') else 0}")
            
            if hasattr(result, 'text') and result.text:
                return result.text
            
            # Try dict-like access as fallback
            try:
                return result['text']
            except Exception:
                pass
            
            # If we got here, something went wrong
            print("Gemini response had no text attribute - using mock")
            return self._get_mock_response()
            
        except Exception as e:
            # Any error (import, API, network) -> return mock
            print(f"Gemini API error: {type(e).__name__}: {str(e)}")
            return self._get_mock_response()
    
    def _get_mock_response(self) -> str:
        """Get mock response for testing"""
        return json.dumps({
            "title": "Sample AI Research Paper",
            "abstract": "This research explores artificial intelligence methods for efficient model training and evaluation.",
            "problem_statement": "How can we improve the efficiency and reliability of complex AI systems?",
            "methodology": "The study uses experimental evaluations, ablation studies, and statistical analysis on benchmark datasets.",
            "novelty": "Introduces a streamlined training pipeline with adaptive optimization.",
            "limitations": ["Evaluated on limited domains", "Requires substantial compute resources"],
            "references": []
        })
    
    def _analyze_with_ollama(self, prompt: str) -> str:
        """
        Analyze using Ollama local API
        
        Args:
            prompt: Analysis prompt
            
        Returns:
            Response text from Ollama
        """
        try:
            response = requests.post(
                f"{self.ollama_url}/api/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "temperature": 0.7
                },
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get("response", "")
            else:
                raise Exception(f"Ollama API returned status {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            raise Exception(f"Cannot connect to Ollama at {self.ollama_url}. Make sure Ollama is running.")
        except Exception as e:
            raise Exception(f"Error with Ollama API: {str(e)}")
    
    def generate_summary(self, text: str) -> str:
        """
        Generate executive summary
        
        Args:
            text: Paper text
            
        Returns:
            Generated summary
        """
        try:
            prompt = f"Summarize this paper in 2-3 sentences:\n\n{text[:4000]}"
            
            # Choose provider
            if self.provider == "ollama":
                return self._analyze_with_ollama(prompt)
            elif self.provider == "gemini":
                return self._analyze_with_gemini(prompt)
            else:  # openai
                response = openai.ChatCompletion.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": "You are an expert academic summarizer."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.7,
                    max_tokens=500
                )
                
                return response.choices[0].message.content
            
        except Exception as e:
            raise Exception(f"Error generating summary: {str(e)}")
    
    def extract_references(self, text: str) -> List[str]:
        """
        Extract references from paper
        """
        import re

        lines = text.split('\n')
        references = []
        in_references = False
        current_reference = []

        ref_section_start = re.compile(r"(references|bibliography)", re.IGNORECASE)
        ref_section_end = re.compile(r"(appendix|acknowledg(e)?ment|conclusion|authors|supplementary)", re.IGNORECASE)
        ref_start_patterns = [
            re.compile(r"^\s*\[?\d+\]?\s*[).]?\s"),  # [1] 1. 1) etc.
            re.compile(r"^\s*•"),
        ]

        for line in lines:
            if not in_references and ref_section_start.search(line):
                in_references = True
                current_reference = []
                continue

            if in_references:
                line_stripped = line.strip()

                # End of references section
                if line_stripped and ref_section_end.search(line_stripped):
                    if current_reference:
                        ref_text = ' '.join(current_reference).strip()
                        if ref_text:
                            references.append(ref_text)
                    current_reference = []
                    in_references = False
                    continue

                if not line_stripped:
                    continue

                # Detect start of a new reference
                is_new_ref = any(p.match(line_stripped) for p in ref_start_patterns)
                if is_new_ref:
                    if current_reference:
                        ref_text = ' '.join(current_reference).strip()
                        if ref_text:
                            references.append(ref_text)
                    current_reference = [line_stripped]
                else:
                    current_reference.append(line_stripped)

        # Add last reference if any
        if current_reference:
            ref_text = ' '.join(current_reference).strip()
            if ref_text and ref_text not in [r.strip() for r in references]:
                references.append(ref_text)

        # Clean up: remove empty, dedupe, normalize whitespace
        seen = set()
        cleaned_refs = []
        for r in references:
            cleaned = ' '.join(r.split())
            if cleaned and cleaned not in seen:
                seen.add(cleaned)
                cleaned_refs.append(cleaned)

        return cleaned_refs[:20]
