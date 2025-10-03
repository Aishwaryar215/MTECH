import requests
import json
import streamlit as st
from utils.prompt_templates import BLUEPRINT_PROMPT

class OpenRouterClient:
    """Handles communication with OpenRouter AI API"""
    
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://openrouter.ai/api/v1/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/streamlit/streamlit",
            "X-Title": "Research Paper to Software Blueprint"
        }
    
    def generate_blueprint(self, research_paper_text, model="google/gemini-2.0-flash-exp:free"):
        """
        Generate software blueprint from research paper text
        
        Args:
            research_paper_text (str): Extracted text from research paper
            model (str): AI model to use for generation
            
        Returns:
            str: Generated software blueprint in markdown format
        """
        try:
            # Prepare the prompt with the research paper content using replace instead of format to avoid curly brace conflicts
            full_prompt = BLUEPRINT_PROMPT.replace("{research_paper}", research_paper_text)
            
            # Prepare request payload
            payload = {
                "model": model,
                "messages": [
                    {
                        "role": "system",
                        "content": "You are an expert technical product architect, system designer, and business analyst. Your task is to transform research papers into comprehensive, actionable software product blueprints."
                    },
                    {
                        "role": "user",
                        "content": full_prompt
                    }
                ],
                "temperature": 0.3,  # Lower temperature for more focused, detailed output
                "max_tokens": 16000,  # Increased for very detailed blueprints
                "top_p": 0.9,
                "frequency_penalty": 0.0,  # Allow repetition for detailed technical specs
                "presence_penalty": 0.1
            }
            
            # Make API request
            response = requests.post(
                self.base_url,
                headers=self.headers,
                json=payload,
                timeout=120  # 2 minutes timeout
            )
            
            # Check for HTTP errors
            response.raise_for_status()
            
            # Parse response
            response_data = response.json()
            
            if "choices" not in response_data or not response_data["choices"]:
                raise Exception("No response choices received from API")
            
            blueprint = response_data["choices"][0]["message"]["content"]
            
            if not blueprint or blueprint.strip() == "":
                raise Exception("Empty response received from API")
            
            # Basic validation for Mermaid syntax issues
            if "```mermaid" in blueprint:
                # Check for common syntax errors that could cause issues
                import re
                mermaid_blocks = re.findall(r'```mermaid(.*?)```', blueprint, re.DOTALL)
                for block in mermaid_blocks:
                    # Check for potential issues in ER diagrams
                    if 'erDiagram' in block:
                        # Look for malformed field definitions
                        if re.search(r'\n\s*\w+\s+\w+\s+\w+\s*\n', block):
                            # This might indicate malformed syntax
                            st.warning("Detected potential diagram syntax issue - continuing with blueprint generation")
            
            return blueprint
            
        except requests.exceptions.RequestException as e:
            if hasattr(e, 'response') and e.response is not None:
                if e.response.status_code == 401:
                    raise Exception("Invalid API key. Please check your OpenRouter API key.")
                elif e.response.status_code == 403:
                    raise Exception("Access forbidden. Please check your API key permissions.")
                elif e.response.status_code == 429:
                    raise Exception("Rate limit exceeded. Please try again in a few minutes.")
                elif e.response.status_code >= 500:
                    raise Exception("OpenRouter service is temporarily unavailable. Please try again later.")
                else:
                    error_detail = ""
                    try:
                        error_data = e.response.json()
                        error_detail = error_data.get("error", {}).get("message", "")
                    except:
                        pass
                    raise Exception(f"API request failed (Status {e.response.status_code}): {error_detail}")
            else:
                raise Exception(f"Network error occurred: {str(e)}")
        
        except json.JSONDecodeError as e:
            raise Exception(f"Invalid response format from API: {str(e)}")
        
        except Exception as e:
            if "Invalid API key" in str(e) or "Access forbidden" in str(e) or "Rate limit" in str(e):
                raise e
            else:
                # Check if this is a Mermaid syntax error
                error_msg = str(e)
                if "int id PK" in error_msg or "string" in error_msg:
                    raise Exception("Diagram syntax error detected. The AI generated invalid Mermaid diagram syntax. Please try again - the system will attempt to generate cleaner diagrams.")
                else:
                    raise Exception(f"Unexpected error during blueprint generation: {str(e)}")
    
    def test_connection(self):
        """
        Test the connection to OpenRouter API
        
        Returns:
            bool: True if connection is successful, False otherwise
        """
        try:
            test_payload = {
                "model": "google/gemini-2.0-flash-exp:free",
                "messages": [
                    {
                        "role": "user",
                        "content": "Hello, this is a test message. Please respond with 'Connection successful'."
                    }
                ],
                "max_tokens": 50
            }
            
            response = requests.post(
                self.base_url,
                headers=self.headers,
                json=test_payload,
                timeout=30
            )
            
            response.raise_for_status()
            return True
            
        except Exception:
            return False
