# Password Strength Checker & Generator

This is a small Python program to check a password and generate a new one. I made it as a terminal program for Task 7.

## What it does

- Checks a password and gives it a strength label and score out of 100.
- Checks the length, lowercase and uppercase letters, numbers and symbols.
- Generates a password based on the length and character types selected by the user.
- Makes sure the generated password contains at least one character from every selected type.
- Can leave out confusing characters like `0`, `O`, `l` and `1`.

## Strength score

The score is a simple guide used by this program, not a guarantee that a password is safe.

| Check | Points |
|---|---:|
| At least 8 characters | 20 |
| At least 12 characters | 20 more |
| Has lowercase letters | 15 |
| Has uppercase letters | 15 |
| Has numbers | 15 |
| Has symbols | 15 |

The labels are:
- Weak: below 40
- Moderate: 40 to 69
- Strong: 70 to 100

## How to run

Python 3 is required. No extra packages are needed.

```bash
python password_tool.py
```

## Sample output

The generated password will be different each time. This is one example run.

```text
Password Strength Checker & Generator

1. Check password strength
2. Generate a password
3. Exit
Choose an option: 1
Enter a password to check: hello123

Password strength: Moderate
Strength score: 50/100

1. Check password strength
2. Generate a password
3. Exit
Choose an option: 2

Choose the character types for your password.
Include lowercase letters? (y/n): y
Include uppercase letters? (y/n): y
Include numbers? (y/n): y
Include symbols? (y/n): y
Enter password length (4 to 128): 16
Exclude confusing characters (0/O and l/1)? (y/n): y

Generated password: A9#kR2!mQ7@pL5$x
Keep this password private.

1. Check password strength
2. Generate a password
3. Exit
Choose an option: 3
Goodbye!
```

## Files

- `password_tool.py` - the main program.

## Note

I used Python's `secrets` module for password generation instead of `random`.
