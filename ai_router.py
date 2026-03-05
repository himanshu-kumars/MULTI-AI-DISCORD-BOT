from apis.gemini_api import GeminiAPI
from apis.claude_api import ClaudeAPI
from apis.openai_api import OpenAIAPI
from apis.groq_api import GroqAPI
from utils.detector import QuestionDetector
from config import Config

class AIRouter:
    """Routes questions to the best AI model"""
    
    def __init__(self):
        # Initialize all APIs
        self.gemini = GeminiAPI()
        self.claude = ClaudeAPI()
        self.openai = OpenAIAPI()
        self.groq = GroqAPI()
        
        # Map of AI names to instances
        self.ai_map = {
            'gemini': self.gemini,
            'claude': self.claude,
            'gpt4': self.openai,
            'groq': self.groq
        }
        
        # Get available AIs
        self.available_ais = [
            name for name, api in self.ai_map.items() 
            if api.enabled
        ]
        
        print(f"🤖 Available AI models: {', '.join(self.available_ais)}")
    
    async def get_response(self, message, conversation_history=None, preferred_ai=None):
        """
        Get AI response with smart routing
        
        Args:
            message: User's message
            conversation_history: List of previous messages
            preferred_ai: Force specific AI (optional)
        
        Returns:
            dict with 'response' and 'ai_used'
        """
        
        # Detect question type
        question_type = QuestionDetector.detect_question_type(message)
        
        # Select AI
        if preferred_ai and preferred_ai in self.available_ais:
            selected_ai = preferred_ai
        else:
            selected_ai = QuestionDetector.select_best_ai(question_type, self.available_ais)
        
        if not selected_ai:
            return {
                'response': "❌ No AI models available. Please configure API keys in .env file.",
                'ai_used': None,
                'question_type': question_type
            }
        
        # Get AI instance
        ai_instance = self.ai_map[selected_ai]
        
        # Try to get response
        response = await ai_instance.get_response(message, conversation_history)
        
        # Fallback to other AIs if failed
        if not response:
            print(f"⚠️ {selected_ai} failed, trying fallback...")
            for fallback_ai in self.available_ais:
                if fallback_ai != selected_ai:
                    fallback_instance = self.ai_map[fallback_ai]
                    response = await fallback_instance.get_response(message, conversation_history)
                    if response:
                        selected_ai = fallback_ai
                        break
        
        if not response:
            return {
                'response': "❌ All AI models failed. Please try again later.",
                'ai_used': None,
                'question_type': question_type
            }
        
        return {
            'response': response,
            'ai_used': selected_ai,
            'question_type': question_type
        }
    
    async def analyze_image(self, image_data, prompt="What's in this image?"):
        """Analyze image using available vision models"""
        
        # Try GPT-4 Vision first
        if self.openai.enabled:
            response = await self.openai.analyze_image(image_data, prompt)
            if response:
                return {'response': response, 'ai_used': 'gpt4-vision'}
        
        # Try Gemini Vision
        if self.gemini.enabled:
            response = await self.gemini.analyze_image(image_data, prompt)
            if response:
                return {'response': response, 'ai_used': 'gemini-vision'}
        
        return {
            'response': "❌ No vision models available. Please configure OpenAI or Gemini API keys.",
            'ai_used': None
        }