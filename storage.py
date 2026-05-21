FILE_NAME = "records.txt"


def save_record(record):
    with open(FILE_NAME, "a") as file:
        file.write(record + "\n")


def load_records():
    file = open(FILE_NAME, "r")
    records = file.readlines()
    file.close()
    return records