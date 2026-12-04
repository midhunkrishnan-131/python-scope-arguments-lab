from datetime import datetime

NOTES_FILE = "notes.txt"


def add_note(note):
    timestamp = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %z")
    with open(NOTES_FILE, "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] {note}\n")


def read_notes():
    try:
        with open(NOTES_FILE, "r", encoding="utf-8") as file:
            for line in file:
                print(line, end="")
    except FileNotFoundError:
        print("No notes found. notes.txt does not exist yet.")


def main():
    while True:
        print("\n1. Add note")
        print("2. Read notes")
        print("3. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            note = input("Enter your note: ").strip()
            if note:
                add_note(note)
                print("Note saved.")
            else:
                print("Note cannot be empty.")

        elif choice == "2":
            read_notes()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
