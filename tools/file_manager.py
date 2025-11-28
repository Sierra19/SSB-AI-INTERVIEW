# tools/file_manager.py
import json
from datetime import datetime

class FileManager:
    def __init__(self, feedback_file="feedback_log.json"):
        self.feedback_file = feedback_file

    def save_feedback(self, question, answer, feedback, score=None):
        entry = {
            "timestamp": str(datetime.now()),
            "question": question,
            "answer": answer,
            "feedback": feedback,
            "score": score
        }
        try:
            with open(self.feedback_file, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            data = []
        data.append(entry)
        with open(self.feedback_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
