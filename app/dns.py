# app/dns.py
# this is fake dns resolver, it will simulate the dns resolution.
import time

class DNSResolver:
    def __init__(self, latency_ms: int = 10):
        self.latency_ms = latency_ms
        self.storage = {
            "www.google.com": "192.168.1.1",
            "www.facebook.com": "192.168.1.2",
            "www.twitter.com": "192.168.1.3",
        }
    
    def register(self, domain: str, ip: str):
        self.storage[domain] = ip
        return True

    def resolve(self, domain: str):
        time.sleep(self.latency_ms / 1000)
        return self.storage.get(domain)