def run_quiz():
    questions = [
        ("What is the output of len([1, 2, 3])?", "3"),
        ("Which keyword defines a function in Python?", "def"),
        ("What symbol starts a comment in Python?", "#"),
        ("What is 2 + 2?", "4"),
        ("Which Python type represents True or False?", "bool"),
    ]

    score = 0

    print("Python Quiz")
    print("Answer each question by entering the requested value.\n")

    for number, (question, correct_answer) in enumerate(questions, start=1):
        answer = input(f"{number}. {question} ").strip()
        if answer.lower() == correct_answer.lower():
            print("Correct!\n")
            score += 1
        else:
            print(f"Incorrect. The answer is {correct_answer}.\n")

    print(f"Your final score is {score} out of {len(questions)}.")


if __name__ == "__main__":
    run_quiz()
