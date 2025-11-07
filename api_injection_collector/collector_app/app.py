from flask import Flask, request, jsonify
import csv, os, uuid, time
from datetime import datetime
from aggregator import extract_features_from_event
from utils import guess_ip_type

app = Flask(__name__)

DATASET_PATH = os.path.join(os.path.dirname(__file__), 'dataset.csv')
HEADER = [
    '_id','inter_api_access_duration(sec)','api_access_uniqueness',
    'sequence_length(count)','vsession_duration(min)','ip_type',
    'num_sessions','num_users','num_unique_apis','source',
    'behavior','behavior_type','classification'
]

# create dataset file if not present
if not os.path.exists(DATASET_PATH):
    with open(DATASET_PATH, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)

@app.route('/collect', methods=['POST'])
def collect():
    event = request.get_json(force=True)
    if not event:
        return jsonify({'error': 'No JSON data received'}), 400

    try:
        # Extract and compute dataset row from the incoming event
        row = extract_features_from_event(event)
        with open(DATASET_PATH, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(row)
        return jsonify({'status': 'success'}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/')
def index():
    return "✅ API Injection Collector running"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=9000, debug=True)
