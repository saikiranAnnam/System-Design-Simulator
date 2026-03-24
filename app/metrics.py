# app/metrics.py
class MetricsCollector:
    def __init__(self):
        self.responses = []

    def record(self, response):
        self.responses.append(response.latency_ms)

    def summary(self):
        if not self.responses:
            return {
                "count": 0,
                "avg_latency_ms": 0,
                "min_latency_ms": 0,
                "max_latency_ms": 0,
            }

        return {
            "count": len(self.responses),
            "avg_latency_ms": round(sum(self.responses) / len(self.responses), 2),
            "min_latency_ms": round(min(self.responses), 2),
            "max_latency_ms": round(max(self.responses), 2),
        }