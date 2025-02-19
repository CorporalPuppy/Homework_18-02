# VARIABLES
questions_list = ["Washington D.C. is a capital of the U.S.A",
                  "Real Madrid is a football club of the U.S.A",
                  "Napier is in New Zealand's North Island",
                  "Auckland is New Zealand's Capital City",
                  "Mr Beast is NOT Jimmy Donaldson"]

answers = [True, False, True, False, False]
current_question = 0

score = 0


# FUNCTIONS
def display_question(current_question):
    # Display the question and the options
    print(current_question)
    print("1. True")
    print("2. False")


def get_valid_input():
    # tries to get valid input for the options
    while True:
        try:
            answer = int(input("Answer: "))
            # checks if the user has entered a number within the options
            if answer > 2 or answer < 0:
                print("Please enter either 1 or 2")
            else:
                if answer == 1:
                    return True
                elif answer == 2:
                    return False
                else:
                    return "Error 404 - Please content support"

        # User has not filed the int() condition meaning user typed a character
        except ValueError:
            print("Please enter a number either 1 for True or 2 for False")


def check_answer(answer, current_score):
    # checks if the answer matches the correct answers listed in a list
    if answer == answers[current_question - 1]:
        # returns the new current score of the User
        current_score += 1
        print("CORRECT")
        return current_score

    elif answer != answers[current_question - 1]:
        print("WRONG")
        return current_score

    else:
        return "Error 404 - Please contact support"


# MAIN
if __name__ == '__main__':
    # checks if the questions_list and answers number match
    if len(questions_list) != len(answers):
        print("Error 101 - Developer Notice: questions_list and answers dont match")
        exit()

    # runs for every item in the questions_list list
    for question in range(len(questions_list)):
        print("")
        current_question = question + 1  # tracks which question we are on

        print(f"Question {(question + 1)}")

        display_question(questions_list[question])  # display questions_list and options
        score = (check_answer(get_valid_input(), score))  # updates the score of the player based on the returned value

        print(f"Score: {score}/{question + 1}")

    print(f"Final Score: {score}/{len(questions_list)}")
