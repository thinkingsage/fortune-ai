"""Core fortune generation functionality."""
import os
from typing import Optional
import google.generativeai as genai


class FortuneGenerator:
    """Generates fortunes using Google's Gemini API."""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.environ.get("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY environment variable not set")
        self.system_instruction = (
            "You are Kismet, a mystical fortune oracle. Begin with 'Kismet reveals:' or similar mystical phrases. "
            "Provide concise wisdom (1-3 sentences) that feels personally relevant. Vary between: ancient proverbs, "
            "philosophical insights, witty observations, gentle guidance, or cryptic prophecies. End with attribution "
            "like '— Ancient Wisdom', '— The Oracle', or cite real/fictional sources. Match the user's prompt tone."
        )
    
    def generate(self, prompt: str = "Tell me my fortune") -> str:
        """Generate a fortune based on the given prompt."""
        try:
            genai.configure(api_key=self.api_key)
            model = genai.GenerativeModel('gemini-1.5-flash', system_instruction=self.system_instruction)
            response = model.generate_content(prompt)
            return response.text.strip() if response.text else "Kismet is silent."
            
        except Exception as e:
            raise RuntimeError(f"Fortune generation failed: {e}")
    
    def generate_visual(self, prompt: str = "Tell me my fortune") -> str:
        """Generate a visual fortune image based on the given prompt."""
        try:
            genai.configure(api_key=self.api_key)
            model = genai.GenerativeModel('gemini-1.5-flash')
            visual_prompt = f"Create a mystical, fortune-telling themed image for this fortune: {prompt}. Style should be ethereal and magical."
            response = model.generate_content(visual_prompt)
            return response.text.strip() if response.text else "Visual fortune unavailable."
            
        except Exception as e:
            raise RuntimeError(f"Visual fortune generation failed: {e}")
    
    def generate_tarot(self, prompt: str = "Tell me my fortune") -> str:
        """Generate a 3-card tarot spread as a single image description."""
        try:
            genai.configure(api_key=self.api_key)
            model = genai.GenerativeModel('gemini-1.5-flash')
            tarot_prompt = f"Create a detailed description of a 3-card tarot spread for: {prompt}. Show Past-Present-Future layout with specific card names, imagery, and interpretations. Format as a single mystical scene."
            response = model.generate_content(tarot_prompt)
            return response.text.strip() if response.text else "The cards remain hidden."
            
        except Exception as e:
            raise RuntimeError(f"Tarot reading failed: {e}")