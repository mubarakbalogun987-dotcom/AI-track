import secrets
import string

MAX_SCORE = 100

# (name shown to the user, characters to pick from)
CHARACTER_GROUPS = [
    ("CAPITAL letters", string.ascii_uppercase),
    ("small letters", string.ascii_lowercase),
    ("numbers", string.digits),
    ("symbols", string.punctuation),
]

# (upper limit, label). Anything at or above the last limit is "Obese".
BMI_CATEGORIES = [
    (18.5, "Underweight"),
    (25, "Normal"),
    (30, "Overweight"),
]


def is_valid_email(email):
    """Return True if the email has text before '@' and a '.' after it."""
    local, _, domain = email.partition("@")
    return bool(local) and "." in domain


def is_positive(number):
    """Return True if the number is greater than 0."""
    return number > 0


def celsius_to_fahrenheit(c):
    """Convert Celsius to Fahrenheit. Raise ValueError for impossible values."""
    if not isinstance(c, (int, float)):
        raise ValueError("Temperature must be a number.")
    if c < -273.15:
        raise ValueError(f"{c}°C is below absolute zero (-273.15°C).")
    return c * 9 / 5 + 32


def calculate_bmi(weight_kg, height_m):
    """Return (bmi, category) for a weight in kg and a height in metres."""
    if weight_kg <= 0 or height_m <= 0:
        raise ValueError("Weight and height must both be greater than 0.")
    if height_m > 3:
        raise ValueError("Height looks too large. Enter it in metres, e.g. 1.75.")

    bmi = weight_kg / height_m ** 2
    category = next(
        (label for limit, label in BMI_CATEGORIES if bmi < limit),
        "Obese",
    )
    return bmi, category


def ask_int(prompt, low, high):
    """Keep asking until the user types a whole number between low and high."""
    while True:
        answer = input(prompt).strip()
        try:
            value = int(answer)
        except ValueError:
            print(f"  '{answer}' is not a whole number. Please type a number like 3.")
            continue
        if low <= value <= high:
            return value
        print(f"  Please choose a number from {low} to {high}.")


def ask_counts(groups):
    """Ask how many characters to use from each group (at least 1 in total)."""
    while True:
        counts = [ask_int(f"How many {name} (0-20)? ", 0, 20) for name, _ in groups]
        if sum(counts) > 0:
            return counts
        print("  Your password would be empty. Please choose at least 1 character.\n")


def build_password(groups, counts):
    """Pick the requested number of characters from each group, then shuffle."""
    rng = secrets.SystemRandom()  # secure randomness, better suited to passwords
    characters = [
        rng.choice(pool)
        for (_, pool), count in zip(groups, counts)
        for _ in range(count)
    ]
    rng.shuffle(characters)
    return "".join(characters)


def generate_passwords():
    """Ask the user what they want, then return a list of mixed passwords."""
    counts = ask_counts(CHARACTER_GROUPS)
    how_many = ask_int("How many passwords do you want (1-10)? ", 1, 10)
    return [build_password(CHARACTER_GROUPS, counts) for _ in range(how_many)]


if __name__ == "__main__":
    # Quick tests: only run when this file itself is run
    print("Testing validator...")
    print(is_valid_email("a@b.com"))        # True
    print(is_positive(-5))                  # False
    print(celsius_to_fahrenheit(37))        # 98.6
    print(calculate_bmi(70, 1.75))          # (22.857142857142858, 'Normal')
    print(generate_passwords())             # asks questions, then shows the list
