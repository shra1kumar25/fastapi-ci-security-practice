"""Security demonstration for safe Python literal evaluation."""

import ast
import os


def main() -> None:
    """Validate application configuration and safely parse user input."""
    password = os.getenv("APP_PASSWORD")

    if not password:
        raise ValueError("APP_PASSWORD is not configured")

    user_input = input("Enter a Python literal: ")
    result = ast.literal_eval(user_input)

    print(result)


if __name__ == "__main__":
    main()
