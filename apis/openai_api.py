from openai import OpenAI
from config import Config
import base64

class OpenAIAPI:
    def __init__(self):
        if Config.OPENAI_API_KEY:
            self.client = OpenAI(api_key=Config.OPENAI_API_KEY)
            self.enabled = True
        else:
            self.enabled = False
    
    async def get_response(self, prompt, conversation_history=None):
        """Get response from GPT-4"""
        try:
            if not self.enabled:
                return None
            
            messages = [{"role": "system", "content": "You are a helpful AI assistant."}]
            
            if conversation_history:
                for msg in conversation_history[-5:]:
                    messages.append({
                        "role": msg['role'],
                        "content": msg['content']
                    })
            
            messages.append({"role": "user", "content": prompt})
            
            response = self.client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=messages,
                max_tokens=1000
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            print(f"❌ OpenAI API Error: {e}")
            return None
    
    async def analyze_image(self, image_data, prompt="What's in this image?"):
        """Analyze image with GPT-4 Vision"""
        try:
            if not self.enabled:
                return None
            
            # Encode image to base64
            base64_image = base64.b64encode(image_data).decode('utf-8')
            
            response = self.client.chat.completions.create(
                model="gpt-4-vision-preview",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{base64_image}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=500
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            print(f"❌ GPT-4 Vision Error: {e}")
            return None