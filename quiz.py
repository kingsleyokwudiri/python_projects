from question import Question

question_prompts = [
    "What color are apples?\n(a) Red/Green\n(b) Purple\n(c) Orange\n\n",
    "What color are bananas?\n(a) Teal\n(b) Magenta\n(c) Yellow\n\n",
    "What color are strawberries?\n(a) Yellow\n(b) Red\n(c) Blue\n\n"
]

questions = [
    Question(question_prompts[0], "a"),
    Question(question_prompts[1], "c"),
    Question(question_prompts[2], "b")
]


def run_test(questions):
    try_again = "yes"
    while try_again == "yes":
        try:
            test = int(input("Type 1 to take your test: "))
        except ValueError:
            print("Press 1 to take your test!")
            continue

        if test == 1:
            score = 0
            for question in questions:
                answer = input(question.prompt).strip().lower()
                if answer == question.answer:
                    score += 1

            if score == 3:
                print("You got: " + str(score) + "/" +
                      str(len(questions)) + "\nCongrats!")
            elif score == 2:
                print("You got: " + str(score) + "/" +
                      str(len(questions)) + "\nGood!")
            else:
                print("You got: " + str(score) + "/" +
                      str(len(questions)) + "\nTry harder next time.")
        else:
            break

        try_again = input("Do you want to try again? (yes/no): ").lower()

    print("Closing...")


if __name__ == "__main__":
    run_test(questions)
