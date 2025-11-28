import os
import google.generativeai as genai

class FeedbackAgent:
"""Generates AI-driven feedback for candidate answers without using any static pools."""
def **init**(self):
self.gen_api_key = os.getenv("GEN_API_KEY")
self.model_name = os.getenv("GEN_MODEL", "gemini-1.5-flash")
if self.gen_api_key:
genai.configure(api_key=self.gen_api_key)

def generate_feedback(self, question, answer):
    """
    Generate brutally honest, SSB-style feedback based on candidate's answer.
    Can suggest improvements, assess seriousness, relevance, examples, and personality traits.
    """
    try:
        model = genai.GenerativeModel(self.model_name)
        prompt = (
            f"You are an SSB Interview Evaluator. The candidate was asked: '{question}'.\n"
            f"Their answer: '{answer}'.\n"
            f"Provide brutally honest feedback. Include:\n"
            "- Relevance of answer\n"
            "- Depth and examples\n"
            "- Assessment of seriousness and personality\n"
            "- Suggestions for improvement\n"
            "Return feedback in 2-3 concise sentences."
        )
        out = model.generate_content(prompt)
        if out and out.text:
            return out.text.strip()
        return "Feedback unavailable due to generation issue."
    except Exception as e:
        print(f"[WARN] Gemini generation failed: {e}")
        return "Feedback unavailable due to generation issue."

def generate_followup(self, question, answer):
    """
    Generate a follow-up question to probe deeper into candidate's response.
    """
    try:
        model = genai.GenerativeModel(self.model_name)
        prompt = (
            f"You are an SSB Interview Evaluator. The candidate was asked: '{question}'\n"
            f"And answered: '{answer}'\n"
            f"Generate one follow-up question to assess candidate's depth, seriousness, "
            "or personality traits. Make it precise and challenging."
        )
        out = model.generate_content(prompt)
        if out and out.text:
            return out.text.strip()
        return None
    except Exception as e:
        print(f"[WARN] Gemini follow-up generation failed: {e}")
        return None
