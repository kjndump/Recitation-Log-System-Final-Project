FILE_NAME = "records.txt"


def save_record(record):
    with open(FILE_NAME, "a") as file:
        file.write(record + "\n")


def load_records():
    try:
        with open(FILE_NAME, "r") as file:
            return file.readlines()
    except FileNotFoundError:
        return []