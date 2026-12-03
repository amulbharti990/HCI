
# Short-Term and Long-Term Memory

short_term_memory = []
long_term_memory = []

# Store short-term memory
def short_term(data):
    short_term_memory.append(data)
    print("Stored in Short-Term Memory")

# Store long-term memory
def long_term(data):
    long_term_memory.append(data)
    print("Stored in Long-Term Memory")

# Display memory
def display():
    print("\nShort-Term Memory:", short_term_memory)
    print("Long-Term Memory:", long_term_memory)

# Main program
short_term("Learn Python")
short_term("Practice AI")

long_term("My name is Rahul")
long_term("I am a Computer Science student")

display()
