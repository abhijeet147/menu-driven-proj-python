def menu():
    while True:
        print("\nChoose a task:")
        print("1. Send Email")
        print("2. Send SMS")
        print("3. Make Phone Call")
        print("4. Post on LinkedIn")
        print("5. Post on Twitter")
        print("6. Post on Facebook")
        print("7. Send WhatsApp")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            print("Call send email function here")
        elif choice == "2":
            print("Call send sms function here")
        elif choice == "3":
            print("Call make call function here")
        elif choice == "4":
            print("Call linkedin post function here")
        elif choice == "5":
            print("Call twitter post function here")
        elif choice == "6":
            print("Call facebook post function here")
        elif choice == "7":
            print("Call whatsapp send function here")
        elif choice == "8":
            break
        else:
            print("Invalid choice")

menu()
