import requests, uuid, time, os
from functools import wraps
from flask import request

COLLECTOR_URL = os.getenv('COLLECTOR_URL', 'http://127.0.0.1:9000')

def track_api(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        response = func(*args, **kwargs)
        duration = (time.time() - start) * 1000

        event = {
            "event_id": str(uuid.uuid4()),
            "timestamp": time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime()),
            "method": request.method,
            "path": request.path,
            "status": getattr(response, 'status_code', 200),
            "latency_ms": duration,
            "user_agent": request.headers.get('User-Agent', ''),
            "client_ip": request.remote_addr,
            "source": os.getenv('APP_NAME', 'flask-app')
        }

        try:
            requests.post(f"{COLLECTOR_URL}/collect", json=event, timeout=2)
        except Exception as e:
            print("Collector send failed:", e)

        return response
    return wrapper
