import re

class QuestionDetector:
    """Detects question type and routes to best AI"""
    
    CODING_KEYWORDS = [
        'code', 'python', 'javascript', 'java', 'function', 'class', 'debug',
        'error', 'syntax', 'programming', 'algorithm', 'script', 'html', 'css',
        'react', 'node', 'api', 'database', 'sql', 'git', 'developer', 'variable',
        'loop', 'array', 'object', 'import', 'export', 'async', 'await'
    ]
    
    CREATIVE_KEYWORDS = [
        'write', 'story', 'poem', 'creative', 'imagine', 'fiction', 'novel',
        'character', 'plot', 'screenplay', 'essay', 'article', 'blog'
    ]
    
    ANALYSIS_KEYWORDS = [
        'analyze', 'compare', 'evaluate', 'assess', 'review', 'critique',
        'examine', 'investigate', 'research', 'study'
    ]
    
    MATH_KEYWORDS = [
        'calculate', 'solve', 'math', 'equation', 'formula', 'number',
        'algebra', 'geometry', 'calculus', 'statistics'
    ]
    
    @staticmethod
    def detect_question_type(message_content):
        """Detect the type of question and return best AI"""
        content_lower = message_content.lower()
        
        # Check for code blocks or coding keywords
        has_code_block = '```' in message_content
        coding_score = sum(1 for keyword in QuestionDetector.CODING_KEYWORDS if keyword in content_lower)
        
        if has_code_block or coding_score >= 2:
            return 'coding'
        
        # Check for creative writing
        creative_score = sum(1 for keyword in QuestionDetector.CREATIVE_KEYWORDS if keyword in content_lower)
        if creative_score >= 1 and len(message_content) > 50:
            return 'creative'
        
        # Check for analysis
        analysis_score = sum(1 for keyword in QuestionDetector.ANALYSIS_KEYWORDS if keyword in content_lower)
        if analysis_score >= 1:
            return 'analysis'
        
        # Check for math
        math_score = sum(1 for keyword in QuestionDetector.MATH_KEYWORDS if keyword in content_lower)
        if math_score >= 1:
            return 'math'
        
        # Default to general
        return 'general'
    
    @staticmethod
    def select_best_ai(question_type, available_ais):
        """Select the best AI model for the question type"""
        
        # Preference mapping
        preferences = {
            'coding': ['claude', 'gpt4', 'gemini', 'groq'],
            'creative': ['gpt4', 'claude', 'gemini', 'groq'],
            'analysis': ['claude', 'gpt4', 'gemini', 'groq'],
            'math': ['gpt4', 'claude', 'gemini', 'groq'],
            'general': ['gemini', 'groq', 'claude', 'gpt4']  # Free first
        }
        
        preferred_order = preferences.get(question_type, preferences['general'])
        
        # Return first available AI from preferred order
        for ai in preferred_order:
            if ai in available_ais:
                return ai
        
        # Fallback to first available
        return available_ais[0] if available_ais else None