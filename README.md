# OTP & Password Generator

A desktop application built with Python and Tkinter for generating secure one-time passcodes (OTPs) and customizable strong passwords locally.

## Features

- **OTP Generator**: Create numeric OTP codes of 4, 6, or 8 digits with leading zeroes preserved
- **Password Generator**: Customizable passwords with selectable character categories (uppercase, lowercase, digits, symbols)
- **Secure Generation**: Uses Python's `secrets` module, not `random`
- **Copy to Clipboard**: One-click copying of generated codes
- **Input Validation**: Clear error messages for invalid inputs
- **No Network Required**: All generation happens locally; no internet connection needed

## Installation

This application uses only Python's standard library. No external packages are required.

## Usage

### Running the Application

```bash
python main.py
```

### Generating an OTP

1. Go to the **OTP Generator** tab
2. Select the desired OTP length (4, 6, or 8 digits)
3. Click **Generate OTP**
4. The OTP appears in the result field; click **Copy OTP** to copy it to the clipboard

### Generating a Password

1. Go to the **Password Generator** tab
2. Enter the desired password length (8-128 characters)
3. Select the character categories to include:
   - Uppercase letters (A-Z)
   - Lowercase letters (a-z)
   - Digits (0-9)
   - Special symbols (`!@#$%^&*()-_=`)
4. Click **Generate Password**
5. The password appears in the result field; click **Copy Password** to copy it

## Security & Privacy

- All codes are generated locally using Python's `secrets` module
- Generated passwords and OTPs are never sent over the internet
- No passwords or OTPs are saved to files or logs
- This tool generates codes locally; it does not send OTPs by SMS/email or verify a user's identity
- Generated passwords are estimates of strength; no password is unbreakable

## Project Structure

```
otp-password-generator/
├── main.py           # Tkinter application and UI event handlers
├── generator.py      # OTP and password generation functions
├── README.md         # This file
├── requirements.txt  # Project dependencies
└── .gitignore        # Git ignore rules
tests/
├── test_generator.py # Automated tests
```

## Running Tests

```bash
python -m unittest discover -s tests
```

## License

This project is open source and available for modification and distribution.

## Future Improvements

- Save generation history locally
- Add password strength indicator
- Export generation settings
- Dark mode theme