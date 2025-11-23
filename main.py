from datetime import datetime
import os

class DuplicateVisitorError(Exception):
    pass

class EarlyEntryError(Exception):
    pass

FILENAME = "visitors.txt"


def ensure_file():
    # Check if the file does NOT exist
    if not os.path.exists(FILENAME):
        # Create the file
        with open(FILENAME, "w") as f:
            pass


def get_last_visitor():
    # Open the visitors file and read all lines into a list
    with open(FILENAME, "r") as f:
        lines = f.readlines()

    # Return None values (no visitor yet) if the file is empty
    if not lines:                      
        return (None, None)

    last_line = lines[-1].strip()

    # Split the last line into visitor name and time
    name, time = last_line.split(" | ")

    return (name, time)



def add_visitor(name):
    # Get the last visitor
    (last_name, last_time) = get_last_visitor()
    now = datetime.now()

    # Check if the new visitor is the same as the previous one
    if last_name == name:
        raise DuplicateVisitorError(f"{name} just signed in. Consecutive entries are not allowed.")
    
    # Check for too-early entry (less than 1 minute ago)
    if last_time is not None:
        # Convert it into a datetime object
        last_time = datetime.fromisoformat(last_time)
        diff_seconds = (now - last_time).total_seconds()
        if diff_seconds < 5 * 60: # 5 minutes
            raise EarlyEntryError("Please wait at least 5 minute before next entry.")

    # Open the visitor file in append mode and log the new visitor
    with open(FILENAME, "a") as f:
        f.write(f"{name} | {now.isoformat()}\n")

def main():
    ensure_file()
    name = input("Enter visitor's name: ")

    try:
        add_visitor(name)
        print("Visitor added successfully!")
    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()