import logging
import json
import uuid
from datetime import datetime

class JsonLogger:
    def __init__(self, name):
        self.logger = logging.getLogger(name)
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter('%(message)s'))
        self.logger.addHandler(handler)
        self.logger.setLevel(logging.INFO)

    def log(self, level, message, extra=None):
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": level,
            "trace_id": str(uuid.uuid4()),
            "message": message,
            "extra": extra or {}
        }
        log_line = json.dumps(log_entry)
        getattr(self.logger, level.lower())(log_line)