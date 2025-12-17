import torch

class JarvisMemory:
    def __init__(self):
        self.history = {}

    def get_history(self, session_id):
        return self.history.get(session_id, None)

    def update_history(self, session_id, history_ids):
        self.history[session_id] = history_ids

    def clear_history(self, session_id):
        if session_id in self.history:
            del self.history[session_id]
