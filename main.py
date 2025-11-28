import os
import time
from agents.question_agent import HybridQuestionAgent
from agents.feedback_agent import FeedbackAgent
from agents.performance_analyzer_ai import PerformanceAnalyzerAI
from agents.performance_visualizer import PerformanceVisualizer

# CLI Colors
class Color:
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    CYAN = "\033[96m"
    BOLD = "\033[1m"
    END = "\033[0m"

def line():
    print(Color.YELLOW + "-" * 60 + Color.END)

def main():
    print(Color.CYAN + Color.BOLD + "\n📌 AI-Driven SSB Interview Trainer — ADVANCED MODE\n" + Color.END)
    line()

    # Load Modules
    question_agent = HybridQuestionAgent()
    feedback_agent = FeedbackAgent()
    analyzer_ai = PerformanceAnalyzerAI()
    visualizer = PerformanceVisualizer()

    # Ask number of questions
    try:
        num_questions = int(input(Color.BOLD + "How many questions do you want today? " + Color.END))
    except:
        print(Color.RED + "Invalid number. Exiting." + Color.END)
        return

    answers_history = []

    # Main interview loop
    for i in range(1, num_questions + 1):
        line()
        print(Color.BOLD + f"🟦 Question {i}:" + Color.END)

        # get question
        question = question_agent.generate_question(i)
        print(Color.GREEN + question + Color.END)

        # user's answer
        answer = input(Color.CYAN + "Your answer: " + Color.END)

        # Follow-up
        follow_q = question_agent.generate_followup(question, answer)
        if follow_q:
            print(Color.BOLD + "\n🔷 Follow-up:" + Color.END)
            print(Color.GREEN + follow_q + Color.END)

            follow_ans = input(Color.CYAN + "Your follow-up answer: " + Color.END)
        else:
            follow_ans = ""

        # Feedback using AI
        print(Color.BOLD + "\n🟩 Brutal Feedback:" + Color.END)
        feedback = feedback_agent.generate_feedback(question, answer)
        print(Color.RED + feedback + Color.END)

        # store for performance summary
        answers_history.append({
            "question": question,
            "answer": answer,
            "feedback": feedback
        })

        time.sleep(0.7)

    # After all questions
    line()
    print(Color.BOLD + "\n📊 Session Summary\n" + Color.END)

    # AI Performance Summary (Module-3)
    analyzer_ai.analyze(answers_history)

    # Ask for graph
    show_graph = input(Color.BOLD + "\nShow performance graph? (y/n): " + Color.END)
    if show_graph.lower() == "y":
        visualizer.show_graph()

    line()
    print(Color.GREEN + Color.BOLD + "\n✔ Session Completed. Good effort.\n" + Color.END)


if __name__ == "__main__":
    main()
