import time
import hashlib

class CacheManager:
    """Simple in-memory cache for responses"""
    
    def __init__(self, expiry_hours=1):
        self.cache = {}
        self.expiry_seconds = expiry_hours * 3600
    
    def _generate_key(self, message):
        """Generate cache key from message"""
        return hashlib.md5(message.lower().encode()).hexdigest()
    
    def get(self, message):
        """Get cached response if exists and not expired"""
        key = self._generate_key(message)
        
        if key in self.cache:
            cached_data = self.cache[key]
            if time.time() - cached_data['timestamp'] < self.expiry_seconds:
                return cached_data['response']
            else:
                # Expired, remove from cache
                del self.cache[key]
        
        return None
    
    def set(self, message, response):
        """Cache a response"""
        key = self._generate_key(message)
        self.cache[key] = {
            'response': response,
            'timestamp': time.time()
        }
    
    def clear(self):
        """Clear all cache"""
        self.cache.clear()
    
    def get_stats(self):
        """Get cache statistics"""
        return {
            'total_entries': len(self.cache),
            'memory_usage_mb': len(str(self.cache)) / (1024 * 1024)
        }