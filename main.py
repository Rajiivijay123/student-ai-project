

print("Welcome to AI School Assistant!")

print("\nChoose your subject:")
print("1. Maths")
print("2. Science")
print("3. English")

choice = input("Enter your choice: ").lower().strip()

if choice == "1" or choice == "maths":

    print("\nWelcome to Maths Quiz!")

    questions = [
        ("What is 10 + 20? ", "30"),
        ("What is 5 * 5? ", "25"),
        ("What is 100 / 10? ", "10")
    ]

elif choice == "2" or choice == "science":

    print("\nWelcome to Science Quiz!")

    questions = [
        ("Which planet is known as the Red Planet? ", "mars"),
        ("What gas do plants absorb? ", "carbon dioxide"),
        ("What is the boiling point of water in Celsius? ", "100")
    ]

elif choice == "3" or choice == "english":

    print("\nWelcome to English Quiz!")

    questions = [
        ("What is the plural of Child? ", "children"),
        ("What is the opposite of Hot? ", "cold"),
        ("Which word is a noun: Run, Book, Quickly? ", "book")
    ]

else:
    print("Please choose a valid subject.")
    questions = []

if questions:

    score = 0

    for question, correct_answer in questions:

        answer = input(question).lower().strip()

        if answer == correct_answer:
            print("Correct! Excellent work!")
            score = score + 1

        else:
            print("Wrong answer!")
            print("Correct answer:", correct_answer)

    print("\nQuiz completed!")
    print("Your final score:", score, "/", len(questions))

    if score == len(questions):
        print("Excellent! Perfect score!")

    elif score >= 2:
        print("Good job! Keep practicing!")

    else:
        print("Keep learning. You can do it!")
