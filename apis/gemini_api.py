import google.generativeai as genai
from config import Config

class GeminiAPI:
    def __init__(self):
        if Config.GEMINI_API_KEY:
            genai.configure(api_key=Config.GEMINI_API_KEY)
            self.model = genai.GenerativeModel('gemini-pro')
            self.vision_model = genai.GenerativeModel('gemini-pro-vision')
            self.enabled = True
        else:
            self.enabled = False
    
    async def get_response(self, prompt, conversation_history=None):
        """Get response from Gemini"""
        try:
            if not self.enabled:
                return None
            
            # Build full prompt with history
            full_prompt = ""
            if conversation_history:
                for msg in conversation_history[-5:]:  # Last 5 messages
                    full_prompt += f"{msg['role']}: {msg['content']}\n"
            full_prompt += f"User: {prompt}\nAssistant:"
            
            response = self.model.generate_content(full_prompt)
            return response.text
        
        except Exception as e:
            print(f"❌ Gemini API Error: {e}")
            return None
    
    async def analyze_image(self, image_data, prompt="What's in this image?"):
        """Analyze image with Gemini Vision"""
        try:
            if not self.enabled:
                return None
            
            import PIL.Image
            import io
            
            image = PIL.Image.open(io.BytesIO(image_data))
            response = self.vision_model.generate_content([prompt, image])
            return response.text
        
        except Exception as e:
            print(f"❌ Gemini Vision Error: {e}")
            return None