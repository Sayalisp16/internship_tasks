import re

def extract_emails():
    try:
        with open("input.txt", "r") as file:
            content = file.read()

        emails = re.findall(
            r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',
            content
        )

        with open("emails.txt", "w") as output:
            for email in emails:
                output.write(email + "\\n")

        print("Emails Extracted Successfully!\\n")

        for email in emails:
            print(email)

        print("\\nSaved in emails.txt")

    except FileNotFoundError:
        print("input.txt not found!")

extract_emails()
