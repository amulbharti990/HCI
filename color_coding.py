
import random

questions = [
    ("Which colour indicates danger?", "red"),
    ("Which colour indicates success?", "green"),
    ("Which colour indicates warning?", "yellow"),
    ("Which colour indicates information?", "blue")
]

def test_interface(colour_coding):
    score = 0

    print("\nColour Coding:", colour_coding)

    random.shuffle(questions)

    for question, answer in questions:
        print("\n", question)

        if colour_coding:
            print("Options: red, green, yellow, blue")
        else:
            print("Options: A, B, C, D")

        user = input("Enter your answer: ").lower()

        if user == answer:
            score += 1

    accuracy = (score / len(questions)) * 100

    print("Correct Answers:", score)
    print("Accuracy:", accuracy, "%")

    return accuracy


print("HCI COLOUR CODING TEST")

a = test_interface(False)
b = test_interface(True)

print("\nFINAL COMPARISON")
print("Without Colour Coding:", a, "%")
print("With Colour Coding:", b, "%")

if b > a:
    print("Colour coding improved accuracy.")
elif b < a:
    print("Colour coding did not improve accuracy.")
else:
    print("Both interfaces have equal accuracy.")
