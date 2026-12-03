"""A simple command-line calculator."""


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference between two numbers."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient of two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def get_number(prompt: str) -> float:
    """Prompt until a valid number is entered."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def main() -> None:
    """Run the interactive calculator."""
    operations = {
        "1": ("Add", add),
        "2": ("Subtract", subtract),
        "3": ("Multiply", multiply),
        "4": ("Divide", divide),
    }

    while True:
        print("\nSimple Calculator")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")

        choice = input("Choose an operation (1-5): ").strip()
        if choice == "5":
            print("Goodbye!")
            break

        operation = operations.get(choice)
        if operation is None:
            print("Invalid choice. Please select 1-5.")
            continue

        name, function = operation
        first = get_number("Enter the first number: ")
        second = get_number("Enter the second number: ")

        try:
            result = function(first, second)
            print(f"{name} result: {result}")
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
