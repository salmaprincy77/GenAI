import json

def load_logs(file_path):
    with open(file_path) as f:
        return json.load(f)  # json.load() expects a single array object

def extract_text(log):
    return f"{log['message']} {log.get('extra', {}).get('callstack', '')}"