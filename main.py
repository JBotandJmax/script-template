from datetime import datetime


def start_coding() -> None:
    """Prompt the user to extend this starter script."""
    print("Add more Python code to this script to extend functionality!")


def date() -> datetime:
    """Return the current date and time."""
    return datetime.now()


def main() -> None:
    start_coding()
    print(date())


if __name__ == "__main__":
    main()
