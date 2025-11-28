import os
import json
from datetime import datetime
import google.generativeai as genai

class PerformanceAnalyzerAI:
"""Analyzes candidate's session performance using Gemini AI for deeper insights."""


def __init__(self):
    self.gen_api_key = os.getenv("GEN_API_KEY")
    self.model_name = os.getenv("GEN_MODEL", "gemini-1.5-flash")
    if self.gen_api_key:
        genai.configure(api_key=self.gen_api_key)

def analyze(self, answers_history):
    """
    Generate AI-assisted overall performance summary.
    Each entry in answers_history should have 'question', 'answer', 'feedback'.
    """
    if not answers_history:
        print("No answers to analyze.")
        return

    try:
        model = genai.GenerativeModel(self.model_name)

        # Prepare session summary prompt
        summary_text = ""
        for idx, entry in enumerate(answers_history, 1):
            summary_text += (
                f"Q{idx}: {entry.get('question')}\n"
                f"A: {entry.get('answer')}\n"
                f"Feedback: {entry.get('feedback')}\n\n"
            )

        prompt = (
            f"You are an expert SSB Interview Evaluator. Based on the following session:\n\n"
            f"{summary_text}\n"
            "Provide an overall performance analysis including:\n"
            "- Cumulative strengths and weaknesses\n"
            "- Seriousness, relevance, and personality assessment\n"
            "- Recommendations for improvement\n"
            "Return your analysis in concise 5-6 sentences."
        )

        out = model.generate_content(prompt)
        analysis = out.text.strip() if out and out.text else "AI analysis unavailable."

        print("\n--- AI Performance Summary ---")
        print(analysis)

        # Save to JSON for session tracking
        try:
            with open("performance_history.json", "r") as f:
                history = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            history = []

        history.append({
            "date": str(datetime.today().date()),
            "analysis": analysis
        })
        with open("performance_history.json", "w") as f:
            json.dump(history, f, indent=2)

        print("\nPerformance saved to performance_history.json")

    except Exception as e:
        print(f"[WARN] Gemini AI analysis failed: {e}")
        print("Falling back to simple summary:")
        self.simple_summary(answers_history)

def simple_summary(self, answers_history):
    """Fallback simple summary if AI fails."""
    total = len(answers_history)
    print(f"\nTotal Questions Answered: {total}")
    for idx, entry in enumerate(answers_history, 1):
        print(f"Q{idx}: {entry['question']}\nA: {entry['answer']}\nFeedback: {entry['feedback']}\n")
    print("No AI analysis available.")

