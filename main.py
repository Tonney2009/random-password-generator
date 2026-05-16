import random
import string


def generate_password(length: int = 12, use_upper: bool = True, use_lower: bool = True,
                      use_digits: bool = True, use_symbols: bool = True) -> str:
    """Generate a random password using the selected character sets."""
    characters = ''
    if use_lower:
        characters += string.ascii_lowercase
    if use_upper:
        characters += string.ascii_uppercase
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if not characters:
        raise ValueError('At least one character set must be enabled.')

    return ''.join(random.choice(characters) for _ in range(length))


def yes_or_no(prompt: str) -> bool:
    while True:
        answer = input(prompt).strip().lower()
        if answer in ('y', 'yes'):
            return True
        if answer in ('n', 'no'):
            return False
        print('Please type y/yes or n/no.')


def get_positive_int(prompt: str, default: int = 12) -> int:
    while True:
        value = input(prompt).strip()
        if not value:
            return default
        if value.isdigit() and int(value) > 0:
            return int(value)
        print('Enter a positive whole number, or press Enter to use the default.')


def main() -> None:
    print('Random Password Generator')
    print('-------------------------')

    length = get_positive_int('Password length (default 12): ', default=12)
    use_upper = yes_or_no('Include uppercase letters? (y/n) [y]: ')
    use_lower = yes_or_no('Include lowercase letters? (y/n) [y]: ')
    use_digits = yes_or_no('Include digits? (y/n) [y]: ')
    use_symbols = yes_or_no('Include symbols? (y/n) [y]: ')

    try:
        password = generate_password(length, use_upper, use_lower, use_digits, use_symbols)
    except ValueError as err:
        print(f'Error: {err}')
        return

    print('\nGenerated password:')
    print(password)


if __name__ == '__main__':
    main()
