#app/response.py
# This file will contain the logic for the response handling.
# the timing(latency) is important because this project is about system design, not just correctness.

from dataclasses import dataclass
from typing import Optional, Dict, Any

@dataclass
class Response:
    status_code: int # 200, 404, 303 etc.
    data: Optional[Any] = None
    message: str ="" # "Success", "Error", "Not Found", "Internal Server Error" etc.
    latency_ms: float = 0.0 # time taken to process the request
