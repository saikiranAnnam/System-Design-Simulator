# request.py
# This file will contain the logic for the request handling.
# in production the http request has method, URL, headers, body, etc.

from dataclasses import dataclass
from typing import Optional, Dict, Any

@dataclass
class Request:
    method: str # GET, POST, PUT, DELETE
    domain: str # www.google.com
    path: str # /search?q=hello
    payload: Optional[Dict[str, Any]] = None
    client_type: str = "web" # web, mobile
