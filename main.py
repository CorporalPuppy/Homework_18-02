#VARIABLES
questions = ["Washington D.C. is a captial of the U.S.A",
             "Real Madrid is a football club of the U.S.A",
             "Napier is in NZ's North Island",
             "Auckland is NZ's Captial City"]

answers = [True, False, True, False]
current_question = 0

#FUNCTION
def display_question(question):
    print(question)
    print("1. True")
    print("2. False")

def get_valid_input():
    while True:
        try:
            answer = int(input("Answer: "))
            if answer > 2 or answer < 0:
                print("Please enter either 1 or 2")
            else:
                if answer == 1:
                    return True
                elif answer == 2:
                    return False
                else:
                    return "Error 404 - Please contant support"
        except ValueError:
            print("Please enter a number either 1 for True or 2 for False")

def check_answer(answer):
    if answer == answers[current_question - 1]:
        return "CORRECT"
    elif answer != answers[current_question - 1]:
        return "WRONG"
    else:
        return "Error 404 - Please contant support"

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    for question in range(len(questions)):
        print("")
        current_question = question + 1
        print(f"Question {(question + 1)}")
        display_question(questions[question])
        print(check_answer(get_valid_input()))
