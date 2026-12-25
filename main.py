import random

def load_questions():
    questions = []

    file = open("questions.txt", "r")

    for line in file:
        line = line.strip()

        if line == "":
            continue

        if "|" in line:
            data = line.split("|")

            question = data[0]
            answer = data[1]

            questions.append([question, answer])

        else:
            print("Invalid question found in file.")

    file.close()

    return questions


def ask_question(question, answer):
    print("\n" + question)

    user_answer = input("Enter your answer: ")

    if user_answer.strip().lower() == answer.strip().lower():
        print("Correct answer!")
        return 1
    else:
        print("Wrong answer!")
        print("Correct answer is:", answer)
        return 0


def quiz_game():

    questions = load_questions()

    if len(questions) == 0:
        print("No questions available.")
        return

    random.shuffle(questions)

    print("\nWELCOME TO PYTHON QUIZ GAME")

    print("Total questions:", len(questions))

    total = int(input("How many questions do you want to play? "))

    if total > len(questions) or total <= 0:
        print("Please enter a valid number.")
        return

    score = 0
    wrong = []

    for i in range(total):

        question = questions[i][0]
        answer = questions[i][1]

        result = ask_question(question, answer)

        if result == 1:
            score = score + 1
        else:
            wrong.append(questions[i])

    percentage = (score / total) * 100

    print("\n========== RESULT ==========")

    print("Total Questions:", total)
    print("Correct Answers:", score)
    print("Wrong Answers:", total - score)
    print("Percentage:", round(percentage, 2), "%")

    if len(wrong) > 0:

        print("\nWrong Questions:")

        for item in wrong:
            print("Question:", item[0])
            print("Correct Answer:", item[1])

    else:
        print("Congratulations! All answers are correct.")


while True:

    quiz_game()

    play = input("\nDo you want to play again? (y/n): ")

    if play.lower() != "y":
        print("Thank you for playing!")
        break
