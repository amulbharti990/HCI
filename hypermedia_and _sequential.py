
# Questionnaire for Learning Systems

print("LEARNING SYSTEM QUESTIONNAIRE")
print("Compare Hypermedia and Sequential Learning Systems\n")

questions = [
    "Which system is easier to use?",
    "Which system is more interesting?",
    "Which system helps you learn faster?",
    "Which system is easier to understand?",
    "Which system do you prefer?"
]

options = ["1. Hypermedia", "2. Sequential", "3. Both"]

hypermedia = 0
sequential = 0
both = 0

for q in questions:
    print("\n" + q)

    for option in options:
        print(option)

    choice = input("Enter choice (1/2/3): ")

    if choice == "1":
        hypermedia += 1
    elif choice == "2":
        sequential += 1
    elif choice == "3":
        both += 1
    else:
        print("Invalid choice")

print("\nQUESTIONNAIRE RESULT")
print("Hypermedia Votes:", hypermedia)
print("Sequential Votes:", sequential)
print("Both Votes:", both)

if hypermedia > sequential:
    print("Users prefer Hypermedia Learning System.")
elif sequential > hypermedia:
    print("Users prefer Sequential Learning System.")
else:
    print("Both systems have equal preference.")
