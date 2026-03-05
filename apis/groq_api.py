from groq import Groq
from config import Config

class GroqAPI:
    def __init__(self):
        if Config.GROQ_API_KEY:
            self.client = Groq(api_key=Config.GROQ_API_KEY)
            self.enabled = True
        else:
            self.enabled = False
    
    async def get_response(self, prompt, conversation_history=None):
        """Get response from Groq (fast LLaMA)"""
        try:
            if not self.enabled:
                return None
            
            messages = []
            
            if conversation_history:
                for msg in conversation_history[-5:]:
                    messages.append({
                        "role": msg['role'],
                        "content": msg['content']
                    })
            
            messages.append({"role": "user", "content": prompt})
            
            response = self.client.chat.completions.create(
                model="llama3-70b-8192",
                messages=messages,
                max_tokens=1024,
                temperature=0.7
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            print(f"❌ Groq API Error: {e}")
            return None