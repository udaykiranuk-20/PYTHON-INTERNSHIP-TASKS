"""Email Extractor: finds all email addresses in a .txt file and saves them to another file."""

import os
import re
import sys

# Matches addresses like name.surname+tag@example.co.uk
EMAIL_PATTERN = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def extract_emails(text):
    """Return a sorted list of unique email addresses found in the text."""
    found = EMAIL_PATTERN.findall(text)
    # Lowercase so Bob@x.com and bob@x.com count as one address
    return sorted({email.lower() for email in found})


def main():
    input_file = sys.argv[1] if len(sys.argv) > 1 else input("Input .txt file: ").strip()
    output_file = sys.argv[2] if len(sys.argv) > 2 else "emails_found.txt"

    if not os.path.isfile(input_file):
        print(f"File not found: {input_file}")
        return

    with open(input_file, "r", encoding="utf-8", errors="ignore") as file:
        text = file.read()

    emails = extract_emails(text)
    if not emails:
        print("No email addresses found.")
        return

    with open(output_file, "w", encoding="utf-8") as file:
        file.write("\n".join(emails) + "\n")

    print(f"Found {len(emails)} unique email(s). Saved to {output_file}:")
    for email in emails:
        print(" ", email)


if __name__ == "__main__":
    main()
