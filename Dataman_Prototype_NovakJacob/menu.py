# Jacob Novak
# DataMan - prototype - M4 - build to M6
# 11/24/2026

import logic

def main():

    choice = ""

    while choice != "3":

        print("\nWelcome to DataMan!")
        print("Let's have some fun with numbers!")

        print("\nPlease Select from the following Menu")
        print("1) Answer Checker")
        print("2) View Progress")
        print("3) Quit")

        choice = input("Choice?: ")

        if choice == "1":

            learner = input("Learner ID: ")

            print("\nStarting Answer Checker...")
            print("Complete all 10 problems!\n")

            for problem_num in range(1, 11):

                a, operation, b, answer = logic.generate_problem()

                print(f"Problem {problem_num}/10")
                print(f"{a} {operation} {b} = ?")

                user_answer = input("Answer: ")

                if logic.submit_answer(learner, user_answer, answer):
                    print("Correct!\n")
                else:
                    print(f"Incorrect! The answer was {answer}\n")

            logic.complete_activity(learner)
            print("Activity Complete!")

        elif choice == "2":

            learner = input("Learner ID: ")

            progress = logic.get_progress(learner)

            print("\nProgress Report")
            print("----------------")
            print("Learner:", learner)
            print("Activities Completed:", progress["activities_completed"])
            print("Attempts:", progress["attempts"])
            print("Correct:", progress["correct"])
            print("Incorrect:", progress["incorrect"])

            if progress["attempts"] > 0:

                accuracy = (
                    progress["correct"]
                    / progress["attempts"]
                ) * 100

                print(f"Accuracy: {accuracy:.1f}%")

        elif choice == "3":

            print("Goodbye!")

        else:

            print("Invalid option.")

if __name__ == "__main__":
    main()