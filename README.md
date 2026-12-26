# Random Password Generator

A beginner-level Python command-line program that creates secure random
passwords from the length and character types you choose.

## Features

- Password length from 8 to 128 characters
- Four character types: uppercase letters, lowercase letters, numbers, symbols
- Requires at least 2 character types
- Includes at least one character from every selected type
- Shows a helpful error message and asks again after invalid input
- Generates as many passwords as you like without restarting

## Requirements

Python 3.6 or newer. There is nothing to install: the program only uses
Python's standard library, so no `requirements.txt` is needed.

## How to run

```
python main.py
```

1. Enter a password length.
2. Enter the numbers of the character types you want, such as `1,2,3`.
3. Copy your password.
4. Enter `y` to make another password or `n` to quit.

## Sample output

```
=== Random Password Generator ===

Password length (8-128): 5
Error: Password length must be at least 8.

Password length (8-128): 8

Character types:
  1. Uppercase letters
  2. Lowercase letters
  3. Numbers
  4. Symbols
Choose at least 2 (example: 1,2,3): 2,3

Your password: fgvebq5r

Generate another password? (y/n): n
Goodbye!
```

A longer session is in [sample_output.txt](sample_output.txt). Your passwords
will be different because they are random. Do not use the sample passwords.

## How it works

1. `check_length` and `check_selection` validate what the user types.
2. `generate_password` picks one character from every selected type, fills the
   remaining places from all selected types, then shuffles the result.
3. `main` repeats these steps until the user chooses to stop.

The program uses the `secrets` module instead of `random` because `secrets` is
designed for passwords and its results cannot be predicted.

## Test cases

Run the automated tests with:

```
python -m unittest -v
```

| # | Input | Expected result |
|---|-------|-----------------|
| 1 | Length `8` | Accepted (minimum) |
| 2 | Length `128` | Accepted (maximum) |
| 3 | Length `7`, `0` or `-5` | Error: must be at least 8 |
| 4 | Length `129` | Error: must be at most 128 |
| 5 | Length `abc`, `8.5` or empty | Error: enter a whole number |
| 6 | Types `1,3` | Accepted |
| 7 | Types `1`, `1,1` or empty | Error: select at least 2 different types |
| 8 | Types `1,5` or `1,x` | Error: not a valid option |
| 9 | Every combination of 2, 3 or 4 types | Correct length, every selected type present, no other characters |
| 10 | Another password: `y` | Asks for a new length and types |
| 11 | Another password: `n` | Prints "Goodbye!" and exits |
| 12 | Another password: `maybe` | Error: enter y or n |

## Project files

| File | Purpose |
|------|---------|
| `main.py` | The program |
| `test_main.py` | Automated tests |
| `sample_output.txt` | Example session |
| `README.md` | This guide |
