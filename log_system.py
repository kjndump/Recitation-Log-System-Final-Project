from storage import save_record, load_records


def add_record(student_name, subject, topic, score, date):
    record = f"Student: {student_name} | Subject: {subject} | Topic:{topic} | Score: {score} | Date:{date}"
    save_record(record)


def view_records():
    records = load_records()

    if not records:
        print("No records found.")
        return

    print(" === RECITATION RECORDS ===")

    for record in records:
        print(record.strip())