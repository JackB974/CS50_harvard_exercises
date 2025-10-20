class Archaeologist:
    ...

class Historian:
    ...

class Student:
    ...

class Geographer:
    ...

class Attribut: #superclass?
    ...

class Help:
    ...

class Point: #make it just a fct?
    ...

questions_answers_history = [
    {"question": "When was Charlemagne crowned emperor?", "answer": "800", "help1": "He was crowned during the IXth century", "help2": "During the first part of the century"},
    {"question": "When did the American Civil War begun?", "answer": "1861", "help1": "The civil war between the southern and northern states of the United states of America took place during the XIXth century", "help2": "At the biginning of the second half of the century"}
]

def main():
    print("Welcome to game name")
    questions()

def choose_char():
    ...

def choose_category():
    ...

def questions(): # is it a class here? got to have a dict : question  + answer //
    for questions in questions_answers_history:
        answer = input(questions["question"])

        if answer == questions["answer"]:
            print("good")
        elif answer != questions["answer"]:
            print(questions["help1"])
            answer = input(questions["question"])
            if answer == questions["answer"]:
                print("good")
            else:
                print(questions["help2"])
                answer = input(questions["question"])
                if answer == questions["answer"]:
                    print ("good")

if __name__ == "__main__":
    main()
