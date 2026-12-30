print("WELCOME TO CUSTOMER SUPPORT CHATBOT")

name = input("Enter your name: ")
print("Hello", name)

print("1. Order Support")
print("2. Payment Support")
print("3. Return and Refund")
print("4. Product Information")
print("5. Exit")

while True:
    choice = input("Enter your choice: ")

    if choice == "1":
        print("Please check your order status.")
    elif choice == "2":
        print("For payment issues, check your payment details.")
    elif choice == "3":
        print("You can request a return or refund.")
    elif choice == "4":
        print("Please check product details on our website.")
    elif choice == "5":
        print("Thank you for visiting!")
        break
    else:
        print("Invalid choice. Try again.")
