from log_system import add_record, view_records


def menu():
    while True:
        print(" === RECITATION LOG SYSTEM ===")
        print("1. Add Record")
        print("2. View Records")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            student_name = input("Enter student name: ")
            subject = input("Enter subject: ")
            topic = input("Enter topic:")
            score = input("Enter recitation score: ")
            date = input("Enter Date:")

            add_record(student_name, subject, topic, score, date)
            print("Record added successfully!")

        elif choice == "2":
            view_records()

        elif choice == "3":
            print("Exiting system...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    menu()