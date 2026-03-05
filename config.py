import os
import sys

# Try to import dotenv
try:
    from dotenv import load_dotenv
    load_dotenv()
    print("✅ dotenv loaded successfully")
except ImportError:
    print("⚠️ python-dotenv not found. Install it: pip install python-dotenv")
    print("⚠️ Reading environment variables directly...")

class Config:
    # Discord
    DISCORD_TOKEN = os.getenv('DISCORD_TOKEN', '')
    BOT_PREFIX = os.getenv('BOT_PREFIX', '!')
    
    # AI API Keys
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', '')
    CLAUDE_API_KEY = os.getenv('CLAUDE_API_KEY', '')
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
    GROQ_API_KEY = os.getenv('GROQ_API_KEY', '')
    
    # Bot Settings
    MAX_MESSAGES_PER_USER_HOUR = int(os.getenv('MAX_MESSAGES_PER_USER_HOUR', 20))
    ENABLE_CACHING = os.getenv('ENABLE_CACHING', 'true').lower() == 'true'
    DEFAULT_AI = os.getenv('DEFAULT_AI', 'gemini')
    
    # AI Model Configuration
    AI_MODELS = {
        'gemini': {
            'name': 'Gemini Pro',
            'enabled': bool(GEMINI_API_KEY),
            'free': True,
            'best_for': ['general', 'fast', 'free']
        },
        'claude': {
            'name': 'Claude 3 Sonnet',
            'enabled': bool(CLAUDE_API_KEY),
            'free': False,
            'best_for': ['coding', 'analysis', 'long-context']
        },
        'gpt4': {
            'name': 'GPT-4 Turbo',
            'enabled': bool(OPENAI_API_KEY),
            'free': False,
            'best_for': ['creative', 'complex', 'reasoning']
        },
        'groq': {
            'name': 'Groq LLaMA',
            'enabled': bool(GROQ_API_KEY),
            'free': True,
            'best_for': ['speed', 'simple']
        }
    }
    
    # Conversation Settings
    MAX_HISTORY_MESSAGES = 10
    CACHE_EXPIRY_HOURS = 1
    
    @classmethod
    def validate(cls):
        """Validate configuration"""
        print("\n" + "="*50)
        print("🔍 CHECKING CONFIGURATION")
        print("="*50)
        
        # Check Discord Token
        if not cls.DISCORD_TOKEN:
            print("❌ ERROR: DISCORD_TOKEN is missing!")
            print("📝 Please add DISCORD_TOKEN to your .env file")
            print("💡 Get it from: https://discord.com/developers/applications")
            sys.exit(1)
        else:
            print(f"✅ Discord Token: Found ({len(cls.DISCORD_TOKEN)} chars)")
        
        # Check AI API Keys
        print("\n🤖 Checking AI API Keys:")
        
        if cls.GEMINI_API_KEY:
            print(f"✅ Gemini API Key: Found")
        else:
            print(f"⚠️  Gemini API Key: Missing (Get free key: https://makersuite.google.com/app/apikey)")
        
        if cls.CLAUDE_API_KEY:
            print(f"✅ Claude API Key: Found")
        else:
            print(f"⚠️  Claude API Key: Missing (Optional)")
        
        if cls.OPENAI_API_KEY:
            print(f"✅ OpenAI API Key: Found")
        else:
            print(f"⚠️  OpenAI API Key: Missing (Optional)")
        
        if cls.GROQ_API_KEY:
            print(f"✅ Groq API Key: Found")
        else:
            print(f"⚠️  Groq API Key: Missing (Optional)")
        
        # Get enabled AIs
        enabled_ais = [name for name, config in cls.AI_MODELS.items() if config['enabled']]
        
        if not enabled_ais:
            print("\n❌ ERROR: No AI API keys configured!")
            print("📝 Please add at least ONE AI API key to your .env file")
            print("\n💡 Recommended: Start with FREE Gemini API")
            print("   Get it here: https://makersuite.google.com/app/apikey")
            sys.exit(1)
        
        print(f"\n✅ Enabled AI Models: {', '.join(enabled_ais)}")
        print("="*50 + "\n")
        
        return True