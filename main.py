# main.py
from app.database import Database
from app.cache import Cache
from app.web_server import WebServer
from app.dns import DNSResolver
from app.user_client import UserClient
from app.metrics import MetricsCollector


def main():
    db = Database(read_latency_ms=50, write_latency_ms=80)
    cache = Cache(latency_ms=5)
    server = WebServer(server_id="server-1", cache=cache, database=db)

    dns = DNSResolver(latency_ms=10)
    dns.register("www.mysite.com", server)

    web_user = UserClient(client_type="web", dns_resolver=dns)
    metrics = MetricsCollector()

    print("\n--- Request 1: expect cache miss, DB read ---")
    response1 = web_user.get_user("www.mysite.com", 1)
    print(response1)
    metrics.record(response1)

    print("\n--- Request 2: expect cache hit ---")
    response2 = web_user.get_user("www.mysite.com", 1)
    print(response2)
    metrics.record(response2)

    print("\n--- Request 3: another user, expect cache miss ---")
    response3 = web_user.get_user("www.mysite.com", 2)
    print(response3)
    metrics.record(response3)

    print("\n--- Cache stats ---")
    print(cache.stats())

    print("\n--- Metrics summary ---")
    print(metrics.summary())


if __name__ == "__main__":
    main()