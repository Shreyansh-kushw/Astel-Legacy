def parse_number(value: str) -> int | float:
    """Parse a numeric string as an int when possible, otherwise as a float."""
    try:
        return int(value)
    except ValueError:
        return float(value)


def main() -> None:
    """Read two numbers from standard input and print their sum."""
    num1 = parse_number(input("Enter first number: ").strip())
    num2 = parse_number(input("Enter second number: ").strip())
    print(num1 + num2)


if __name__ == "__main__":
    main()
