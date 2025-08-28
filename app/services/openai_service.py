from typing import Optional
from datetime import datetime
from openai import OpenAI
from app.core.auth_config import auth_settings


class OpenAIService:
    """Service for handling OpenAI interactions."""
    
    def __init__(self):
        self.api_key = auth_settings.OPENAI_API_KEY
        self.client = None
        if self.api_key:
            self.client = OpenAI(api_key=self.api_key)
    
    def is_available(self) -> bool:
        """Check if OpenAI is available (API key configured)."""
        return bool(self.api_key and self.client)
    
    async def analyze_symptoms(self, message: str) -> dict:
        """Analyze symptoms using OpenAI or return stub response."""
        timestamp = datetime.now()
        
        if self.is_available():
            try:
                response = self.client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a helpful health assistant. Provide general health information based on symptoms described. Always remind users to consult healthcare professionals for proper diagnosis and treatment. Keep responses concise and helpful."
                        },
                        {
                            "role": "user", 
                            "content": f"I have these symptoms: {message}"
                        }
                    ],
                    max_tokens=300,
                    temperature=0.7
                )
                
                ai_response = response.choices[0].message.content.strip()
                
                return {
                    "user_message": message,
                    "ai_response": ai_response,
                    "source": "openai",
                    "model": "gpt-3.5-turbo",
                    "timestamp": timestamp
                }
                
            except Exception as e:
                # Fallback to stub if OpenAI fails
                return self._get_stub_response(message, timestamp)
        else:
            # Return stub response when no API key
            return self._get_stub_response(message, timestamp)
    
    def _get_stub_response(self, message: str, timestamp: datetime) -> dict:
        """Generate a stub response when OpenAI is not available."""
        stub_responses = [
            "Thank you for sharing your symptoms. I recommend consulting with a healthcare professional for proper diagnosis and treatment.",
            "Based on general health information, it's important to monitor your symptoms. Please contact your doctor if symptoms persist or worsen.",
            "Your health is important. While I can provide general information, please seek medical advice from a qualified healthcare provider.",
            "I understand your concern about these symptoms. For accurate diagnosis and appropriate treatment, please consult with a medical professional.",
            "Thank you for reaching out. For personalized medical advice regarding your symptoms, I recommend speaking with your healthcare provider."
        ]
        
        response_index = hash(message.lower()) % len(stub_responses)
        ai_response = stub_responses[response_index]
        
        return {
            "user_message": message,
            "ai_response": ai_response,
            "source": "stub",
            "model": "none",
            "timestamp": timestamp
        }


def get_openai_service() -> OpenAIService:
    """Get OpenAI service instance."""
    return OpenAIService()
