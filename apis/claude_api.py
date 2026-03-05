from anthropic import Anthropic
from config import Config

class ClaudeAPI:
    def __init__(self):
        if Config.CLAUDE_API_KEY:
            self.client = Anthropic(api_key=Config.CLAUDE_API_KEY)
            self.enabled = True
        else:
            self.enabled = False
    
    async def get_response(self, prompt, conversation_history=None):
        """Get response from Claude"""
        try:
            if not self.enabled:
                return None
            
            # Build messages from history
            messages = []
            if conversation_history:
                for msg in conversation_history[-5:]:
                    messages.append({
                        "role": "user" if msg['role'] == 'user' else "assistant",
                        "content": msg['content']
                    })
            
            messages.append({
                "role": "user",
                "content": prompt
            })
            
            response = self.client.messages.create(
                model="claude-3-sonnet-20240229",
                max_tokens=1024,
                messages=messages
            )
            
            return response.content[0].text
        
        except Exception as e:
            print(f"❌ Claude API Error: {e}")
            return None