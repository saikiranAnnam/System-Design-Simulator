# app/cache.py
# this is fake cache, it will simulate the cache operations.
import time

class Cache:
    def __init__(self, latency_ms: int = 5):
        self.latency_ms = latency_ms
        self.storage = {}
        self.hits = 0
        self.misses = 0

    def get(self, key: str): 
        time.sleep(self.latency_ms / 1000)
        if key in self.storage:
            self.hits += 1
            return self.storage[key]
        self.misses += 1
        return None

    def put(self, key: str, value: dict):
        time.sleep(self.latency_ms / 1000)
        self.storage[key] = value

    def delete(self, key: str):
        if key in self.storage:
            del self.storage[key]
    
    def stats(self):
        total = self.hits + self.misses
        hit_rate = (self.hits / total * 100) if total > 0 else 0
        return {
            "hits": self.hits,
            "misses": self.misses,
            "hit_rate_percentage": round(hit_rate, 2),
        }
