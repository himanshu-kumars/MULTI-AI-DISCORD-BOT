import discord
from discord.ext import commands
import asyncio
import io
import aiohttp
from config import Config
from ai_router import AIRouter
from utils.cache_manager import CacheManager
from utils.rate_limiter import RateLimiter
from collections import defaultdict

# Import beautiful terminal UI
from terminal_ui import ui, show_startup_sequence, show_config_status, show_models_status, log_event

# Show startup animation
show_startup_sequence()

# Validate configuration
print()
Config.validate()

# Show configuration status
show_config_status(Config)

# Bot setup
intents = discord.Intents.default()
intents.message_content = True
intents.messages = True

bot = commands.Bot(command_prefix=Config.BOT_PREFIX, intents=intents)

# Initialize components
ui.print_section_header("INITIALIZING COMPONENTS")
print()

log_event("info", "Initializing AI Router")
ai_router = AIRouter()

log_event("info", "Initializing Cache Manager")
cache_manager = CacheManager(expiry_hours=Config.CACHE_EXPIRY_HOURS)

log_event("info", "Initializing Rate Limiter")
rate_limiter = RateLimiter(max_messages_per_hour=Config.MAX_MESSAGES_PER_USER_HOUR)

# Show AI models status
print()
show_models_status(Config.AI_MODELS)

# Conversation history per user
conversation_history = defaultdict(list)

# Statistics
stats = {
    'total_messages': 0,
    'ai_usage': defaultdict(int),
    'cache_hits': 0
}

def add_to_history(user_id, role, content):
    """Add message to conversation history"""
    conversation_history[user_id].append({
        'role': role,
        'content': content
    })
    
    if len(conversation_history[user_id]) > Config.MAX_HISTORY_MESSAGES:
        conversation_history[user_id] = conversation_history[user_id][-Config.MAX_HISTORY_MESSAGES:]

def get_ai_emoji(ai_name):
    """Get emoji for AI model"""
    emojis = {
        'gemini': '💎',
        'claude': '🧠',
        'gpt4': '🤖',
        'groq': '⚡',
        'gemini-vision': '👁️',
        'gpt4-vision': '🔍'
    }
    return emojis.get(ai_name, '🤖')

@bot.event
async def on_ready():
    print()
    ui.print_startup_complete(str(bot.user), len(bot.guilds))
    
    log_event("success", f"Bot logged in as {bot.user}")
    log_event("success", f"Connected to {len(bot.guilds)} servers")
    log_event("info", f"Available AIs: {', '.join(ai_router.available_ais)}")
    
    # Set bot status
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.listening,
            name=f"{Config.BOT_PREFIX}help | Multi-AI Assistant"
        )
    )
    
    print()
    ui.print_welcome_message()
    print()
    ui.print_line()
    print()

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    
    # Log message event
    log_event("message", f"Message from {message.author}", f"in #{message.channel}")
    
    await bot.process_commands(message)

@bot.command(name='ask', aliases=['a'])
async def ask_command(ctx, *, question):
    """Ask a question to the AI"""
    
    log_event("command", f"!ask command", f"by {ctx.author}")
    
    if not rate_limiter.is_allowed(ctx.author.id):
        log_event("warning", f"Rate limit exceeded", f"user: {ctx.author}")
        await ctx.send(f"⏰ You've reached your message limit ({Config.MAX_MESSAGES_PER_USER_HOUR}/hour). Please try again later.")
        return
    
    if Config.ENABLE_CACHING:
        cached_response = cache_manager.get(question)
        if cached_response:
            stats['cache_hits'] += 1
            log_event("info", "Response served from cache")
            await ctx.send(f"💾 **Cached Response:**\n\n{cached_response['text']}\n\n*From cache (saved time & cost)*")
            return
    
    async with ctx.typing():
        user_history = conversation_history[ctx.author.id]
        result = await ai_router.get_response(question, user_history)
        
        if result['response']:
            stats['total_messages'] += 1
            if result['ai_used']:
                stats['ai_usage'][result['ai_used']] += 1
            
            log_event("success", f"Response generated", f"AI: {result['ai_used']}")
            
            add_to_history(ctx.author.id, 'user', question)
            add_to_history(ctx.author.id, 'assistant', result['response'])
            
            if Config.ENABLE_CACHING:
                cache_manager.set(question, {
                    'text': result['response'],
                    'ai': result['ai_used']
                })
            
            ai_emoji = get_ai_emoji(result['ai_used'])
            ai_name = Config.AI_MODELS.get(result['ai_used'], {}).get('name', result['ai_used'])
            question_type = result.get('question_type', 'general')
            
            embed = discord.Embed(
                title="",
                description=result['response'][:4000],
                color=discord.Color.blue()
            )
            embed.set_footer(text=f"{ai_emoji} {ai_name} • Type: {question_type} • {len(result['response'])} chars")
            
            await ctx.send(embed=embed)
        else:
            log_event("error", "Failed to generate response")
            await ctx.send("❌ Sorry, I couldn't process your question. Please try again.")

@bot.command(name='stats')
async def stats_command(ctx):
    """Show bot statistics"""
    
    log_event("command", "!stats command", f"by {ctx.author}")
    
    embed = discord.Embed(
        title="📊 Bot Statistics",
        color=discord.Color.gold()
    )
    
    embed.add_field(name="Total Messages", value=stats['total_messages'], inline=True)
    embed.add_field(name="Cache Hits", value=stats['cache_hits'], inline=True)
    embed.add_field(name="Your Remaining", value=rate_limiter.get_remaining(ctx.author.id), inline=True)
    
    ai_usage_text = "\n".join([f"{get_ai_emoji(ai)} {ai}: {count}" for ai, count in stats['ai_usage'].items()])
    if ai_usage_text:
        embed.add_field(name="AI Usage", value=ai_usage_text, inline=False)
    
    cache_stats = cache_manager.get_stats()
    embed.add_field(name="Cache Entries", value=cache_stats['total_entries'], inline=True)
    
    await ctx.send(embed=embed)
    
    # Also show in terminal
    print()
    ui.print_stats_dashboard({
        'Total Messages': stats['total_messages'],
        'Cache Hits': stats['cache_hits'],
        'AI Usage': dict(stats['ai_usage']),
        'Cache Entries': cache_stats['total_entries']
    })

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        log_event("warning", f"Unknown command", f"by {ctx.author}")
        await ctx.send(f"❌ Unknown command. Use `{Config.BOT_PREFIX}help` for available commands.")
    elif isinstance(error, commands.MissingRequiredArgument):
        log_event("warning", f"Missing argument", f"command by {ctx.author}")
        await ctx.send(f"❌ Missing argument. Use `{Config.BOT_PREFIX}help` for usage.")
    else:
        log_event("error", f"Command error: {str(error)}")
        await ctx.send("❌ An error occurred. Please try again.")

# Run the bot
if __name__ == "__main__":
    try:
        print()
        log_event("info", "Starting Discord bot...")
        print()
        ui.print_line("─", ui.Colors.BRIGHT_GREEN)
        print()
        bot.run(Config.DISCORD_TOKEN)
    except KeyboardInterrupt:
        print()
        ui.print_line("─", ui.Colors.BRIGHT_RED)
        log_event("warning", "Bot stopped by user (Ctrl+C)")
        print()
    except Exception as e:
        ui.print_error_box(
            "BOT STARTUP FAILED",
            str(e),
            "Check your .env file and API keys"
        )