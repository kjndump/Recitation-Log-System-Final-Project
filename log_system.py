from storage import save_record, load_records


def add_record(student_name, subject, score):
    record = f"Student: {student_name} | Subject: {subject} | Score: {score}"
    save_record(record)


def view_records():
    records = load_records()

    if not records:
        print("No records found.")
        return

    print("\n=== RECITATION RECORDS ===")

    for record in records:
        print(record.strip())