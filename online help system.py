
# Online Help System

help_data = {
    "password": "To reset your password, click on Forgot Password and follow the instructions.",
    "login": "Enter your username and password to log in.",
    "registration": "Click on Sign Up and fill in the required details.",
    "payment": "You can make payments using debit card, credit card or UPI.",
    "contact": "Contact customer support through email or phone."
}

print("===== ONLINE HELP SYSTEM =====")

while True:
    topic = input("\nEnter help topic (or exit): ").lower().strip()

    if topic == "exit":
        print("Thank you for using Online Help System!")
        break

    found = False

    for key in help_data:
        if topic in key:
            print("\nAnswer:", help_data[key])
            found = True
            break

    if not found:
        print("Sorry! No help topic found.")
