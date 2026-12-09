# Password-Generator
A lightweight, command-line password generator built with Python's secrets module for cryptographically strong, customizable passwords.
# Secure Password Generator

A simple, command-line Python tool that generates cryptographically strong, random passwords with customizable length and character options.

## Features

* **Cryptographically Secure:** Uses Python's built-in `secrets` module instead of `random` to generate unpredictable passwords.
* **Customizable Length:** Allows you to specify your desired password length (minimum 4 characters, defaults to 16 if invalid input is given).
* **Flexible Character Sets:** Lets you choose whether to include uppercase letters, numbers, and symbols alongside lowercase letters.
* **Guaranteed Complexity:** Ensures that at least one character from every selected category is included in the final password before shuffling.

## Prerequisites

* Python 3.6 or higher (no external libraries required; uses only standard Python modules `string` and `secrets`).

## How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd your-repo-name
   ```

2. **Run the script:**
   ```bash
   python password_generator.py
   ```
   *(Note: Replace `password_generator.py` with the actual name of your Python file.)*

## Example Usage

```text
Secure Password Generator Tool
Entre the password lenght(should be of 16 charcters)12
Include Uppercase letters? (y/n, default y):y
Include Numbers? (y/n, default y):y
Include Symbols? (y/n, default y):n
Secured Password:k8M2pL9xQ4vR
```

## How It Works

1. **Input Validation:** Checks that the requested password length is at least 4 characters.
2. **Character Selection:** Guarantees at least one character from each enabled type (lowercase, uppercase, digits, symbols) is added first.
3. **Random Fill & Shuffle:** Fills the remaining length using `secrets.choice()` and shuffles the final list using `secrets.SystemRandom().shuffle()` so the character order isn't predictable.
