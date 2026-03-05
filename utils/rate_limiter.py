import time
from collections import defaultdict

class RateLimiter:
    """Rate limiting for users"""
    
    def __init__(self, max_messages_per_hour=20):
        self.max_messages = max_messages_per_hour
        self.user_messages = defaultdict(list)
    
    def is_allowed(self, user_id):
        """Check if user is allowed to send message"""
        current_time = time.time()
        one_hour_ago = current_time - 3600
        
        # Clean old messages
        self.user_messages[user_id] = [
            timestamp for timestamp in self.user_messages[user_id]
            if timestamp > one_hour_ago
        ]
        
        # Check limit
        if len(self.user_messages[user_id]) >= self.max_messages:
            return False
        
        # Add current message
        self.user_messages[user_id].append(current_time)
        return True
    
    def get_remaining(self, user_id):
        """Get remaining messages for user"""
        current_time = time.time()
        one_hour_ago = current_time - 3600
        
        recent_messages = [
            timestamp for timestamp in self.user_messages[user_id]
            if timestamp > one_hour_ago
        ]
        
        return max(0, self.max_messages - len(recent_messages))
    
    def reset_user(self, user_id):
        """Reset limit for specific user"""
        if user_id in self.user_messages:
            del self.user_messages[user_id]