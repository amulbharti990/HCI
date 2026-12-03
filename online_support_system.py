
# Online Support System

print("===== ONLINE SUPPORT SYSTEM =====")
print("Welcome! How can I help you?")

while True:
    print("\n1. Account Help")
    print("2. Login Problem")
    print("3. Payment Help")
    print("4. Contact Support")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Please check your account details.")

    elif choice == "2":
        print("Try resetting your password.")

    elif choice == "3":
        print("Please check your payment status.")

    elif choice == "4":
        print("Contact: support@example.com")

    elif choice == "5":
        print("Thank you for using Online Support!")
        break

    else:
        print("Invalid choice! Try again.")
