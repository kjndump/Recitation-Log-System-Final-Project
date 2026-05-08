recitation_log = []


def add_student():
    name = input("Enter student name: ")
    subject = input("Enter subject: ")
    score = input("Enter recitation score: ")

    record = {
        "name": name,
        "subject": subject,
        "score": score
    }

    recitation_log.append(record)
    print("\nRecord added successfully!\n")


def view_records():
    if not recitation_log:
        print("\nNo records found.\n")
        return

    print("\n--- Recitation Records ---")
    for i, record in enumerate(recitation_log, start=1):
        print(f"{i}. Name: {record['name']}")
        print(f"   Subject: {record['subject']}")
        print(f"   Score: {record['score']}\n")


def search_student():
    search_name = input("Enter student name to search: ")

    found = False
    for record in recitation_log:
        if record["name"].lower() == search_name.lower():
            print("\nStudent Found:")
            print(f"Name: {record['name']}")
            print(f"Subject: {record['subject']}")
            print(f"Score: {record['score']}\n")
            found = True

    if not found:
        print("\nStudent not found.\n")


def main():
    while True:
        print("===== Recitation Log System =====")
        print("1. Add Record")
        print("2. View Records")
        print("3. Search Student")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_records()
        elif choice == "3":
            search_student()
        elif choice == "4":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.\n")


# Run the program
main()