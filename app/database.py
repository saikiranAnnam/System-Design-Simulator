# app/database.py

import time

class Database:
    # this is fake database, it will simulate the database operations.
    # need to create some in memory data structure to simulate the database.
    def __init__(self, read_latency_ms: int = 50, write_latency_ms: int = 80):
        self.read_latency_ms = read_latency_ms
        self.write_latency_ms = write_latency_ms
        self.storage = {
            "user:1" : {
                "id": 1,
                "name": "Sai",
                "role": "student",   
            },
            "user:2" : {
                "id": 2,
                "name": "Raj",
                "role": "student",
            },
            "user:3" : {
                "id": 3,
                "name": "Ravi",
                "role": "engineer",
            },
        }
        
    # read operation 
    def read(self, key: str):
        time.sleep(self.read_latency_ms / 1000)
        return self.storage.get(key, None)

    # write operation
    def write(self, key:str, value:dict):
        time.sleep(self.write_latency_ms / 1000)
        self.storage[key] = value
        return True
