class AnswerAgent:
    def evaluate_answer(self, answer, question):
        """
        Returns: score (0-5), feedback (string)
        """
        score = 0
        feedback = []

        answer = answer.strip()
        q_lower = question.lower()
        a_lower = answer.lower()

        # ----------------
        # Check length
        # ----------------
        if len(answer.split()) < 5:
            feedback.append("Answer too short, expand.")
            score += 1
        else:
            score += 2  # base score for proper length

        # ----------------
        # Check if CA question
        # ----------------
        if any(word in q_lower for word in ["economic", "ai", "policy", "climate", "defence"]):
            if any(k in a_lower for k in ["example", "data", "growth", "impact"]):
                score += 2
            else:
                feedback.append("Add specific examples or reasoning.")

        # ----------------
        # Check behavioural / personality
        # ----------------
        if any(word in q_lower for word in ["qualities", "failure", "leadership", "motivate", "risk"]):
            if any(k in a_lower for k in ["i", "my", "learn", "experience", "decision", "responsible"]):
                score += 2
            else:
                feedback.append("Show reflection, personal insight, and seriousness.")

        # Cap score to max 5
        score = min(score, 5)

        if score < 3:
            feedback.append("Work on clarity, examples, and depth.")

        return score, " | ".join(feedback)
