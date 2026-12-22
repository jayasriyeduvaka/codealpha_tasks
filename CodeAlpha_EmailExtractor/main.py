
import re

def extract_emails(filename):
    try:
        with open(filename, "r") as file:
            text = file.read()

        pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

        emails = re.findall(pattern, text)

        return emails

    except FileNotFoundError:
        print("Error: File not found!")
        return []


def save_emails(emails):
    with open("extracted_emails.txt", "w") as file:
        for email in emails:
            file.write(email + "\n")

    print("\nResults saved to extracted_emails.txt")


def main():
    print("===== EMAIL ADDRESS EXTRACTOR =====")

    filename = "sample.txt"

    emails = extract_emails(filename)

    if emails:
        print("\nExtracted Email Addresses:")

        for email in emails:
            print(email)

        print("\nTotal Emails Found:", len(emails))

        save_emails(emails)

    else:
        print("\nNo email addresses found.")


if __name__ == "__main__":
    main()
