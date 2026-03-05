"""
Beautiful Terminal UI for Multi-AI Discord Bot
"""

import os
import sys
import time
from datetime import datetime
import platform

# ANSI Color codes
class Colors:
    # Basic colors
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    ITALIC = '\033[3m'
    UNDERLINE = '\033[4m'
    
    # Foreground colors
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    
    # Bright foreground colors
    BRIGHT_BLACK = '\033[90m'
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_WHITE = '\033[97m'
    
    # Background colors
    BG_BLACK = '\033[40m'
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'
    BG_MAGENTA = '\033[45m'
    BG_CYAN = '\033[46m'
    BG_WHITE = '\033[47m'

class TerminalUI:
    def __init__(self):
        self.width = 80
        self.enable_colors = True
        
        # Enable ANSI colors on Windows
        if platform.system() == 'Windows':
            os.system('color')
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('cls' if platform.system() == 'Windows' else 'clear')
    
    def print_banner(self):
        """Print awesome ASCII banner"""
        banner = f"""
{Colors.BRIGHT_CYAN}{Colors.BOLD}
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║   ███╗   ███╗██╗   ██╗██╗  ████████╗██╗      █████╗ ██╗                 ║
║   ████╗ ████║██║   ██║██║  ╚══██╔══╝██║     ██╔══██╗██║                 ║
║   ██╔████╔██║██║   ██║██║     ██║   ██║     ███████║██║                 ║
║   ██║╚██╔╝██║██║   ██║██║     ██║   ██║     ██╔══██║██║                 ║
║   ██║ ╚═╝ ██║╚██████╔╝███████╗██║   ██║     ██║  ██║██║                 ║
║   ╚═╝     ╚═╝ ╚═════╝ ╚══════╝╚═╝   ╚═╝     ╚═╝  ╚═╝╚═╝                 ║
║                                                                           ║
║               █████╗ ██╗    ██████╗  ██████╗ ████████╗                  ║
║              ██╔══██╗██║    ██╔══██╗██╔═══██╗╚══██╔══╝                  ║
║              ███████║██║    ██████╔╝██║   ██║   ██║                     ║
║              ██╔══██║██║    ██╔══██╗██║   ██║   ██║                     ║
║              ██║  ██║██║    ██████╔╝╚██████╔╝   ██║                     ║
║              ╚═╝  ╚═╝╚═╝    ╚═════╝  ╚═════╝    ╚═╝                     ║
║                                                                           ║
║              {Colors.BRIGHT_YELLOW}🤖 MULTI-AI DISCORD BOT v1.0 🤖{Colors.BRIGHT_CYAN}                       ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
{Colors.RESET}
"""
        print(banner)
    
    def print_line(self, char="═", color=Colors.BRIGHT_BLUE):
        """Print a decorative line"""
        print(f"{color}{char * self.width}{Colors.RESET}")
    
    def print_section_header(self, title):
        """Print a beautiful section header"""
        print(f"\n{Colors.BRIGHT_MAGENTA}{Colors.BOLD}")
        print(f"╔{'═' * (self.width - 2)}╗")
        print(f"║{title.center(self.width - 2)}║")
        print(f"╚{'═' * (self.width - 2)}╝")
        print(f"{Colors.RESET}")
    
    def print_box(self, lines, color=Colors.BRIGHT_CYAN):
        """Print content in a box"""
        max_len = max(len(line) for line in lines)
        
        print(f"{color}┌{'─' * (max_len + 2)}┐{Colors.RESET}")
        for line in lines:
            print(f"{color}│{Colors.RESET} {line.ljust(max_len)} {color}│{Colors.RESET}")
        print(f"{color}└{'─' * (max_len + 2)}┘{Colors.RESET}")
    
    def print_status(self, label, value, status="info"):
        """Print status line with icon"""
        icons = {
            "success": f"{Colors.BRIGHT_GREEN}✓{Colors.RESET}",
            "error": f"{Colors.BRIGHT_RED}✗{Colors.RESET}",
            "warning": f"{Colors.BRIGHT_YELLOW}⚠{Colors.RESET}",
            "info": f"{Colors.BRIGHT_BLUE}ℹ{Colors.RESET}",
            "loading": f"{Colors.BRIGHT_CYAN}⟳{Colors.RESET}"
        }
        
        icon = icons.get(status, icons["info"])
        print(f"{icon} {Colors.BOLD}{label}:{Colors.RESET} {value}")
    
    def print_ai_model(self, name, status, description):
        """Print AI model status"""
        if status == "enabled":
            icon = f"{Colors.BRIGHT_GREEN}●{Colors.RESET}"
            status_text = f"{Colors.BRIGHT_GREEN}ACTIVE{Colors.RESET}"
        else:
            icon = f"{Colors.BRIGHT_RED}●{Colors.RESET}"
            status_text = f"{Colors.BRIGHT_RED}DISABLED{Colors.RESET}"
        
        print(f"{icon} {Colors.BOLD}{name.ljust(20)}{Colors.RESET} [{status_text}] - {description}")
    
    def print_progress_bar(self, current, total, label="Progress", bar_length=40):
        """Print animated progress bar"""
        percent = current / total
        filled = int(bar_length * percent)
        bar = '█' * filled + '░' * (bar_length - filled)
        
        print(f"\r{label}: {Colors.BRIGHT_CYAN}[{bar}]{Colors.RESET} {int(percent * 100)}%", end='', flush=True)
        
        if current == total:
            print()  # New line when complete
    
    def print_startup_animation(self):
        """Show cool startup animation"""
        frames = [
            "⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"
        ]
        
        stages = [
            "Initializing system",
            "Loading AI models",
            "Connecting to Discord",
            "Starting services"
        ]
        
        for stage in stages:
            for i in range(20):
                frame = frames[i % len(frames)]
                print(f"\r{Colors.BRIGHT_YELLOW}{frame}{Colors.RESET} {stage}{'.' * (i % 4)}", end='', flush=True)
                time.sleep(0.05)
            print(f"\r{Colors.BRIGHT_GREEN}✓{Colors.RESET} {stage} - Complete!{' ' * 20}")
    
    def print_system_info(self):
        """Print system information"""
        self.print_section_header("SYSTEM INFORMATION")
        
        info = [
            f"OS: {platform.system()} {platform.release()}",
            f"Python: {platform.python_version()}",
            f"Architecture: {platform.machine()}",
            f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        ]
        
        for item in info:
            self.print_status(item.split(':')[0], item.split(':')[1], "info")
    
    def print_config_check(self, config_data):
        """Print configuration check results"""
        self.print_section_header("CONFIGURATION CHECK")
        
        for key, value in config_data.items():
            if value:
                self.print_status(key, "Configured ✓", "success")
            else:
                self.print_status(key, "Not configured", "warning")
    
    def print_ai_models_status(self, models):
        """Print AI models status"""
        self.print_section_header("AI MODELS STATUS")
        
        for model_name, model_info in models.items():
            status = "enabled" if model_info.get('enabled') else "disabled"
            description = ", ".join(model_info.get('best_for', []))
            self.print_ai_model(model_info.get('name', model_name), status, description)
    
    def print_startup_complete(self, bot_name, servers):
        """Print startup complete message"""
        print(f"\n{Colors.BG_GREEN}{Colors.BLACK}{Colors.BOLD}")
        print(f"{'  BOT ONLINE  '.center(self.width)}")
        print(f"{Colors.RESET}\n")
        
        self.print_status("Bot Name", bot_name, "success")
        self.print_status("Connected Servers", str(servers), "success")
        self.print_status("Status", "Ready to serve!", "success")
        
        print(f"\n{Colors.BRIGHT_GREEN}{Colors.BOLD}{'═' * self.width}{Colors.RESET}")
        print(f"{Colors.BRIGHT_YELLOW}💡 Bot is now listening for commands!{Colors.RESET}")
        print(f"{Colors.BRIGHT_GREEN}{Colors.BOLD}{'═' * self.width}{Colors.RESET}\n")
    
    def print_event_log(self, event_type, message, details=""):
        """Print event log entry"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        colors = {
            "message": Colors.BRIGHT_CYAN,
            "command": Colors.BRIGHT_YELLOW,
            "error": Colors.BRIGHT_RED,
            "success": Colors.BRIGHT_GREEN,
            "info": Colors.BRIGHT_BLUE
        }
        
        color = colors.get(event_type, Colors.WHITE)
        
        print(f"{Colors.BRIGHT_BLACK}[{timestamp}]{Colors.RESET} {color}{event_type.upper()}{Colors.RESET}: {message}", end="")
        if details:
            print(f" {Colors.DIM}({details}){Colors.RESET}")
        else:
            print()
    
    def print_stats_dashboard(self, stats):
        """Print live statistics dashboard"""
        self.clear_screen()
        self.print_banner()
        
        self.print_section_header("LIVE STATISTICS DASHBOARD")
        
        print(f"\n{Colors.BRIGHT_CYAN}╔══════════════════════════════════════╗{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET}  📊 USAGE STATISTICS                {Colors.BRIGHT_CYAN}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}╠══════════════════════════════════════╣{Colors.RESET}")
        
        for key, value in stats.items():
            if isinstance(value, dict):
                print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET}  {Colors.BOLD}{key}:{Colors.RESET}".ljust(48) + f"{Colors.BRIGHT_CYAN}║{Colors.RESET}")
                for sub_key, sub_value in value.items():
                    print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET}    • {sub_key}: {sub_value}".ljust(48) + f"{Colors.BRIGHT_CYAN}║{Colors.RESET}")
            else:
                print(f"{Colors.BRIGHT_CYAN}║{Colors.RESET}  {Colors.BOLD}{key}:{Colors.RESET} {value}".ljust(48) + f"{Colors.BRIGHT_CYAN}║{Colors.RESET}")
        
        print(f"{Colors.BRIGHT_CYAN}╚══════════════════════════════════════╝{Colors.RESET}\n")
    
    def print_table(self, headers, rows):
        """Print a beautiful table"""
        col_widths = [max(len(str(row[i])) for row in [headers] + rows) for i in range(len(headers))]
        
        # Top border
        print(f"{Colors.BRIGHT_CYAN}┌", end="")
        for i, width in enumerate(col_widths):
            print("─" * (width + 2), end="")
            if i < len(col_widths) - 1:
                print("┬", end="")
        print(f"┐{Colors.RESET}")
        
        # Headers
        print(f"{Colors.BRIGHT_CYAN}│{Colors.RESET}", end="")
        for i, (header, width) in enumerate(zip(headers, col_widths)):
            print(f" {Colors.BOLD}{header.ljust(width)}{Colors.RESET} ", end="")
            print(f"{Colors.BRIGHT_CYAN}│{Colors.RESET}", end="")
        print()
        
        # Middle border
        print(f"{Colors.BRIGHT_CYAN}├", end="")
        for i, width in enumerate(col_widths):
            print("─" * (width + 2), end="")
            if i < len(col_widths) - 1:
                print("┼", end="")
        print(f"┤{Colors.RESET}")
        
        # Rows
        for row in rows:
            print(f"{Colors.BRIGHT_CYAN}│{Colors.RESET}", end="")
            for i, (cell, width) in enumerate(zip(row, col_widths)):
                print(f" {str(cell).ljust(width)} ", end="")
                print(f"{Colors.BRIGHT_CYAN}│{Colors.RESET}", end="")
            print()
        
        # Bottom border
        print(f"{Colors.BRIGHT_CYAN}└", end="")
        for i, width in enumerate(col_widths):
            print("─" * (width + 2), end="")
            if i < len(col_widths) - 1:
                print("┴", end="")
        print(f"┘{Colors.RESET}")
    
    def print_welcome_message(self):
        """Print welcome message with instructions"""
        messages = [
            f"{Colors.BRIGHT_YELLOW}🚀 Welcome to Multi-AI Discord Bot!{Colors.RESET}",
            "",
            "This bot intelligently routes questions to the best AI model.",
            "",
            f"{Colors.BRIGHT_GREEN}Available Commands:{Colors.RESET}",
            "  !ask <question>  - Ask anything",
            "  !image          - Analyze images",
            "  !code           - Get coding help",
            "  !stats          - View statistics",
            "  !help           - Show all commands",
            "",
            f"{Colors.BRIGHT_CYAN}Monitoring started... Waiting for events.{Colors.RESET}"
        ]
        
        for msg in messages:
            print(msg)
    
    def print_error_box(self, title, message, suggestion=""):
        """Print error message in a box"""
        print(f"\n{Colors.BRIGHT_RED}╔{'═' * (self.width - 2)}╗{Colors.RESET}")
        print(f"{Colors.BRIGHT_RED}║{Colors.RESET} {Colors.BOLD}{Colors.BRIGHT_RED}❌ {title}{Colors.RESET}".ljust(self.width + 20) + f"{Colors.BRIGHT_RED}║{Colors.RESET}")
        print(f"{Colors.BRIGHT_RED}╠{'═' * (self.width - 2)}╣{Colors.RESET}")
        
        for line in message.split('\n'):
            print(f"{Colors.BRIGHT_RED}║{Colors.RESET} {line}".ljust(self.width + 10) + f"{Colors.BRIGHT_RED}║{Colors.RESET}")
        
        if suggestion:
            print(f"{Colors.BRIGHT_RED}║{Colors.RESET} ".ljust(self.width + 10) + f"{Colors.BRIGHT_RED}║{Colors.RESET}")
            print(f"{Colors.BRIGHT_RED}║{Colors.RESET} {Colors.BRIGHT_YELLOW}💡 Suggestion:{Colors.RESET} {suggestion}".ljust(self.width + 30) + f"{Colors.BRIGHT_RED}║{Colors.RESET}")
        
        print(f"{Colors.BRIGHT_RED}╚{'═' * (self.width - 2)}╝{Colors.RESET}\n")
    
    def print_api_test_results(self, results):
        """Print API test results"""
        self.print_section_header("API CONNECTION TESTS")
        
        headers = ["AI Model", "Status", "Response Time"]
        rows = []
        
        for api_name, result in results.items():
            status = f"{Colors.BRIGHT_GREEN}✓ Connected{Colors.RESET}" if result['success'] else f"{Colors.BRIGHT_RED}✗ Failed{Colors.RESET}"
            response_time = f"{result.get('response_time', 'N/A')} ms" if result['success'] else "N/A"
            rows.append([api_name, status, response_time])
        
        self.print_table(headers, rows)

# Create global instance
ui = TerminalUI()

# Example usage functions
def show_startup_sequence():
    """Complete startup sequence"""
    ui.clear_screen()
    ui.print_banner()
    ui.print_system_info()
    time.sleep(0.5)
    print()
    ui.print_startup_animation()

def show_config_status(config):
    """Show configuration status"""
    config_data = {
        "Discord Token": bool(config.DISCORD_TOKEN),
        "Gemini API": bool(config.GEMINI_API_KEY),
        "Claude API": bool(config.CLAUDE_API_KEY),
        "OpenAI API": bool(config.OPENAI_API_KEY),
        "Groq API": bool(config.GROQ_API_KEY)
    }
    ui.print_config_check(config_data)

def show_models_status(models):
    """Show AI models status"""
    ui.print_ai_models_status(models)

def log_event(event_type, message, details=""):
    """Log an event"""
    ui.print_event_log(event_type, message, details)

def show_stats(stats):
    """Show statistics dashboard"""
    ui.print_stats_dashboard(stats)