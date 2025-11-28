import json
from datetime import datetime
from agents.question_agent import DynamicQuestionAgent
from agents.feedback_agent import FeedbackAgent

class MainAgent:
def **init**(self):
self.question_agent = DynamicQuestionAgent()
self.feedback_agent = FeedbackAgent()
self.answers_history = []

```
def get_positive_int(self, prompt):
    while True:
        try:
            val = int(input(prompt))
            if val <= 0:
                raise ValueError
            return val
        except ValueError:
            print("Enter a positive integer.")

def run(self):
    print("\n--- Dynamic SSB Question Session ---\n")
    num_questions = self.get_positive_int("How many questions do you want today? ")

    for _ in range(num_questions):
        # Generate question
        question = self.question_agent.get_question()
        print(f"\nQuestion: {question}")
        
        # Get candidate answer
        answer = input("Your answer: ")

        # Generate AI feedback
        feedback = self.feedback_agent.generate_feedback(question, answer)

        # Generate follow-up question if needed
        follow_up = self.feedback_agent.generate_followup(question, answer)
        if follow_up:
            print(f"Follow-up: {follow_up}")
            follow_up_answer = input("Your answer: ")
            feedback += " | " + self.feedback_agent.generate_feedback(question, follow_up_answer)
            answer += " | " + follow_up_answer

        print(f"Feedback: {feedback}\n")

        # Save each question-answer-feedback set
        self.answers_history.append({
            "question": question,
            "answer
```
