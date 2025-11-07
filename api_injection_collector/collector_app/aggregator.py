import uuid, time
from datetime import datetime
from utils import guess_ip_type

def extract_features_from_event(event):
    """
    Convert one incoming API event JSON to a dataset row.
    """
    _id = str(uuid.uuid4())
    inter_api_access_duration = event.get('latency_ms', 0) / 1000.0
    api_access_uniqueness = hash(event.get('path', '')) % 1000  # placeholder uniqueness
    sequence_length = 1
    vsession_duration = 0.0
    ip_type = guess_ip_type(event.get('client_ip', ''))
    num_sessions = 1
    num_users = 1
    num_unique_apis = 1
    source = event.get('source', 'unknown')
    behavior = 'Unknown'
    behavior_type = 'Unknown'
    classification = 'Unknown'

    return [
        _id, inter_api_access_duration, api_access_uniqueness,
        sequence_length, vsession_duration, ip_type, num_sessions,
        num_users, num_unique_apis, source, behavior,
        behavior_type, classification
    ]
