"""Secure OTP and password generation using Python's secrets module."""

import string
import secrets


def generate_otp(length: int = 6) -> str:
    """Generate a numeric OTP string of the specified length.

    Args:
        length: Number of digits (4, 6, or 8). Default is 6.

    Returns:
        A numeric string OTP preserving leading zeroes.
    """
    if length not in (4, 6, 8):
        raise ValueError("OTP length must be 4, 6, or 8")
    alphabet = string.digits
    return "".join(secrets.choice(alphabet) for _ in range(length))


def generate_password(
    length: int = 16,
    uppercase: bool = True,
    lowercase: bool = True,
    digits: bool = True,
    symbols: bool = True,
) -> str:
    """Generate a secure password with configurable character categories.

    At least one character from each selected category is included when the
    chosen length can accommodate them. The final result is shuffled.

    Args:
        length: Total password length. Default is 16. Must be 8-128.
        uppercase: Include uppercase letters (A-Z). Default True.
        lowercase: Include lowercase letters (a-z). Default True.
        digits: Include digits (0-9). Default True.
        symbols: Include special symbols. Default True.

    Returns:
        A securely generated password string.

    Raises:
        ValueError: If length is outside 8-128 or no categories are selected
            when the result cannot satisfy the requirements.
    """
    if length < 8 or length > 128:
        raise ValueError("Password length must be between 8 and 128")

    # Build character pools
    uppercase_letters = string.ascii_uppercase if uppercase else ""
    lowercase_letters = string.ascii_lowercase if lowercase else ""
    digit_chars = string.digits if digits else ""
    symbol_chars = "!@#$%^&*()-_=+" if symbols else ""

    # Count how many categories are selected
    selected_categories = sum(
        [bool(uppercase), bool(lowercase), bool(digits), bool(symbols)]
    )

    if selected_categories == 0:
        raise ValueError("At least one character category must be selected")

    # Ensure at least one character from each selected category
    min_required = selected_categories
    if length < min_required:
        raise ValueError(
            f"Password length ({length}) is too short for {selected_categories} "
            f"selected categories. Minimum length: {min_required}."
        )

    # Reserve one slot per selected category
    remaining = length - min_required

    chars = []

    if uppercase:
        chars.append(secrets.choice(uppercase_letters))
    if lowercase:
        chars.append(secrets.choice(lowercase_letters))
    if digits:
        chars.append(secrets.choice(digit_chars))
    if symbols:
        chars.append(secrets.choice(symbol_chars))

    # Fill the rest with random choices from all selected pools
    all_pool = uppercase_letters + lowercase_letters + digit_chars + symbol_chars
    if all_pool:
        chars.extend(secrets.choice(all_pool) for _ in range(remaining))

    # Shuffle the characters in place
    secrets.SystemRandom().shuffle(chars)  # using secrets for shuffle too

    return "".join(chars)