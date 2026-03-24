#app/webserver.py
import time
from app.response import Response

class WebServer:
    def __init__(self, server_id: str, cache, database):
        self.server_id = server_id
        self.cache = cache
        self.database = database
    
    def handle_request(self, request):
        start_time = time.perf_counter()
        
        if request.method == "GET" and request.path.startswith("/user/"):
            user_id = request.path.split("/")[-1]
            key = f"user:{user_id}"   

            cached_data = self.cache.get(key)
            if cached_data is not None:
                latency_ms = (time.perf_counter() - start_time) * 1000
                return Response(
                    status_code = 200,
                    data = {
                        "source": "cache",
                        "server_id": self.server_id,
                        "result": cached_data,
                    },
                    message = "Cache hit",
                    latency_ms = round(latency_ms, 2),
                )
            
            db_data = self.database.read(key)
            if db_data is None:
                latency_ms = (time.perf_counter() - start_time) * 1000
                return Response(
                    status_code=404,
                    data=None,
                    message="User not found",
                    latency_ms = round(latency_ms, 2),
                )

            self.cache.put(key, db_data)
            latency_ms = (time.perf_counter() - start_time) * 1000
            return Response(
                status_code = 200,
                data = {
                    "source": "database",
                    "server_id": self.server_id,
                    "result": db_data,
                },
                message="Cache miss, fetched from database",
                latency_ms = round(latency_ms, 2),
            )
        
        latency_ms = (time.perf_counter() - start_time) * 1000
        return Response(
            status_code = 400,
            data = None,
            message = "Unsupported route",
            latency_ms=round(latency_ms, 2),
        )