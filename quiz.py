import threading
import time


def timed_input(prompt, timeout):
    user_answer = [None]

    def get_input():
        user_answer[0] = input(prompt)

    thread = threading.Thread(target=get_input)
    thread.daemon = True
    thread.start()
    thread.join(timeout)

    if thread.is_alive():
        return None
    return user_answer[0]


def run_quiz():
    questions = [
        {
            "question": "1. What is the capital of India?",
            "options": ["A. Mumbai", "B. New Delhi", "C. Kolkata", "D. Chennai"],
            "answer": "B"
        },
        {
            "question": "2. Which language is commonly used for Machine Learning?",
            "options": ["A. Python", "B. HTML", "C. CSS", "D. Excel"],
            "answer": "A"
        },
        {
            "question": "3. What does CPU stand for?",
            "options": ["A. Central Process Unit",
                        "B. Central Processing Unit",
                        "C. Computer Personal Unit",
                        "D. Central Power Unit"],
            "answer": "B"
        }
    ]

    score = 0
    time_limit = 10

    print("You have", time_limit, "seconds for each question.\n")

    for q in questions:
        print("\n" + q["question"])
        for option in q["options"]:
            print(option)

        answer = timed_input(
            f"Enter your answer (A/B/C/D) within {time_limit} seconds: ",
            time_limit
        )

        if answer is None:
            print("Time's up! No answer recorded.")
        elif answer.upper() == q["answer"]:
            print("Correct!")
            score += 1
        else:
            print("Wrong! Correct answer is", q["answer"])

    print("\nQuiz Completed!")
    print("Your final score is:", score, "/", len(questions))


if __name__ == "__main__":
    run_quiz()
