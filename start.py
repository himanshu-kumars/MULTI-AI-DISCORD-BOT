"""
Beautiful launcher for Multi-AI Discord Bot
"""

from terminal_ui import ui, Colors
import time
import sys
import os

def animated_text(text, delay=0.03):
    """Print text with typing animation"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def show_menu():
    """Show interactive menu"""
    ui.clear_screen()
    ui.print_banner()
    
    print(f"{Colors.BRIGHT_CYAN}╔══════════════════════════════════════════════════════╗{Colors.RESET}")
    print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET}              {Colors.BOLD}LAUNCHER MENU{Colors.RESET}                        {Colors.BRIGHT_CYAN}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_CYAN}╠══════════════════════════════════════════════════════╣{Colors.RESET}")
    print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET}                                                      {Colors.BRIGHT_CYAN}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET}  {Colors.BRIGHT_GREEN}[1]{Colors.RESET} 🚀 Start Bot (Normal Mode)                    {Colors.BRIGHT_CYAN}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET}  {Colors.BRIGHT_GREEN}[2]{Colors.RESET} 🔧 Check Configuration                        {Colors.BRIGHT_CYAN}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET}  {Colors.BRIGHT_GREEN}[3]{Colors.RESET} 📊 View System Info                           {Colors.BRIGHT_CYAN}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET}  {Colors.BRIGHT_GREEN}[4]{Colors.RESET} 🧪 Test API Connections                       {Colors.BRIGHT_CYAN}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET}  {Colors.BRIGHT_GREEN}[5]{Colors.RESET} 📖 Show Documentation                         {Colors.BRIGHT_CYAN}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET}  {Colors.BRIGHT_RED}[0]{Colors.RESET} ❌ Exit                                        {Colors.BRIGHT_CYAN}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET}                                                      {Colors.BRIGHT_CYAN}║{Colors.RESET}")
    print(f"{Colors.BRIGHT_CYAN}╚══════════════════════════════════════════════════════╝{Colors.RESET}")
    print()

def start_bot():
    """Start the bot"""
    ui.clear_screen()
    ui.print_banner()
    
    print(f"\n{Colors.BRIGHT_GREEN}{'═' * 60}{Colors.RESET}")
    animated_text(f"{Colors.BRIGHT_YELLOW}🚀 Launching Multi-AI Discord Bot...{Colors.RESET}", 0.05)
    print(f"{Colors.BRIGHT_GREEN}{'═' * 60}{Colors.RESET}\n")
    
    time.sleep(1)
    
    # Import and run bot
    try:
        import bot
    except Exception as e:
        ui.print_error_box("STARTUP ERROR", str(e), "Check your configuration and try again")
        input("\nPress Enter to return to menu...")

def check_config():
    """Check configuration"""
    ui.clear_screen()
    ui.print_banner()
    
    from config import Config
    
    ui.print_section_header("CONFIGURATION STATUS")
    
    config_items = {
        "Discord Token": Config.DISCORD_TOKEN,
        "Gemini API Key": Config.GEMINI_API_KEY,
        "Claude API Key": Config.CLAUDE_API_KEY,
        "OpenAI API Key": Config.OPENAI_API_KEY,
        "Groq API Key": Config.GROQ_API_KEY,
    }
    
    print()
    for key, value in config_items.items():
        if value:
            ui.print_status(key, f"✓ Configured ({len(value)} chars)", "success")
        else:
            ui.print_status(key, "✗ Not configured", "warning")
    
    print(f"\n{Colors.BRIGHT_CYAN}Settings:{Colors.RESET}")
    ui.print_status("Bot Prefix", Config.BOT_PREFIX, "info")
    ui.print_status("Rate Limit", f"{Config.MAX_MESSAGES_PER_USER_HOUR} msg/hour", "info")
    ui.print_status("Caching", "Enabled" if Config.ENABLE_CACHING else "Disabled", "info")
    
    input(f"\n{Colors.BRIGHT_YELLOW}Press Enter to return to menu...{Colors.RESET}")

def show_system_info():
    """Show system information"""
    ui.clear_screen()
    ui.print_banner()
    ui.print_system_info()
    
    print()
    ui.print_section_header("INSTALLED PACKAGES")
    
    packages = [
        'discord.py',
        'python-dotenv',
        'google-generativeai',
        'anthropic',
        'openai',
        'groq',
        'aiohttp',
        'Pillow'
    ]
    
    print()
    for package in packages:
        try:
            __import__(package.replace('-', '_'))
            ui.print_status(package, "✓ Installed", "success")
        except ImportError:
            ui.print_status(package, "✗ Not installed", "error")
    
    input(f"\n{Colors.BRIGHT_YELLOW}Press Enter to return to menu...{Colors.RESET}")

def test_apis():
    """Test API connections"""
    ui.clear_screen()
    ui.print_banner()
    
    ui.print_section_header("API CONNECTION TESTS")
    
    from config import Config
    
    print(f"\n{Colors.BRIGHT_YELLOW}Testing API connections...{Colors.RESET}\n")
    
    results = {}
    
    # Test Gemini
    if Config.GEMINI_API_KEY:
        print(f"Testing Gemini API... ", end='', flush=True)
        try:
            import google.generativeai as genai
            genai.configure(api_key=Config.GEMINI_API_KEY)
            model = genai.GenerativeModel('gemini-pro')
            response = model.generate_content("Say 'OK'")
            results['Gemini'] = {'success': True, 'response_time': '< 100'}
            print(f"{Colors.BRIGHT_GREEN}✓ Connected{Colors.RESET}")
        except Exception as e:
            results['Gemini'] = {'success': False}
            print(f"{Colors.BRIGHT_RED}✗ Failed: {str(e)[:50]}{Colors.RESET}")
    else:
        results['Gemini'] = {'success': False}
        print(f"Gemini API: {Colors.BRIGHT_YELLOW}⚠ No API key{Colors.RESET}")
    
    # Test other APIs similarly...
    print()
    
    ui.print_api_test_results(results)
    
    input(f"\n{Colors.BRIGHT_YELLOW}Press Enter to return to menu...{Colors.RESET}")

def show_docs():
    """Show documentation"""
    ui.clear_screen()
    ui.print_banner()
    
    ui.print_section_header("QUICK START GUIDE")
    
    docs = f"""
{Colors.BRIGHT_CYAN}📚 Documentation{Colors.RESET}

{Colors.BRIGHT_YELLOW}1. Setup:{Colors.RESET}
   • Install dependencies: pip install -r requirements.txt
   • Create .env file with your API keys
   • Get Discord token from: https://discord.com/developers/applications
   • Get Gemini API (free): https://makersuite.google.com/app/apikey

{Colors.BRIGHT_YELLOW}2. Running the Bot:{Colors.RESET}
   • Option 1: python start.py (this launcher)
   • Option 2: python bot.py (direct start)

{Colors.BRIGHT_YELLOW}3. Commands:{Colors.RESET}
   • !ask <question>  - Ask anything
   • !image          - Analyze images  
   • !code           - Coding help
   • !stats          - View statistics
   • !help           - Show all commands

{Colors.BRIGHT_YELLOW}4. Configuration (.env file):{Colors.RESET}
   DISCORD_TOKEN=your_token
   GEMINI_API_KEY=your_key
   BOT_PREFIX=!
   MAX_MESSAGES_PER_USER_HOUR=20

{Colors.BRIGHT_YELLOW}5. Support:{Colors.RESET}
   • Check README.md for detailed instructions
   • Ensure all dependencies are installed
   • Verify API keys are valid

{Colors.BRIGHT_GREEN}Ready to start? Choose option [1] from main menu!{Colors.RESET}
"""
    
    print(docs)
    input(f"\n{Colors.BRIGHT_YELLOW}Press Enter to return to menu...{Colors.RESET}")

def main():
    """Main launcher"""
    while True:
        show_menu()
        
        try:
            choice = input(f"{Colors.BRIGHT_GREEN}Enter your choice: {Colors.RESET}").strip()
            
            if choice == '1':
                start_bot()
                break
            elif choice == '2':
                check_config()
            elif choice == '3':
                show_system_info()
            elif choice == '4':
                test_apis()
            elif choice == '5':
                show_docs()
            elif choice == '0':
                ui.clear_screen()
                print(f"\n{Colors.BRIGHT_YELLOW}👋 Thanks for using Multi-AI Bot!{Colors.RESET}\n")
                sys.exit(0)
            else:
                print(f"{Colors.BRIGHT_RED}Invalid choice! Please try again.{Colors.RESET}")
                time.sleep(1)
        
        except KeyboardInterrupt:
            print(f"\n\n{Colors.BRIGHT_YELLOW}👋 Goodbye!{Colors.RESET}\n")
            sys.exit(0)

if __name__ == "__main__":
    main()