import json

class SessionRecorder:
    """Handles storing all Q/A + Feedback during the session."""

    def __init__(self):
        self.answers_history = []

    def record(self, question, answer, feedback):
        """
        Save one entry into the in-session list.
        """
        entry = {
            "question": question,
            "answer": answer,
            "feedback": feedback
        }
        self.answers_history.append(entry)

    def get_history(self):
        """
        Return the full session history.
        """
        return self.answers_history

    def save_to_json(self, filename="session_data.json"):
        """
        Save the session to a JSON file for permanent storage.
        """
        with open(filename, "w") as f:
            json.dump(self.answers_history, f, indent=2)
        print(f"Session saved to {filename}")
