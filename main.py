import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Sender email details
SENDER_EMAIL = "shahzaibarshad2610@gmail.com"
APP_PASSWORD = "gxhm enuy wzrt dqay"

# Predefined recipient list
recipient_emails = [
    "shahzaibarshad786@gmail.com",
    "itxzaino2202@gmail.com",
    "azkawork27@gmail.com",
    "example4@gmail.com",
    "example5@gmail.com",
    "zabiarshad02@gmail.com"

]

# Email content
subject = "Internship Task Email Automation"
message_body = """
Hello,

This is a test email sent using my Email Automation System project.
This project was created as part of my Python internship task.

Best regards,
Shahzaib Arshad
"""

def send_email():
    try:
        # Connect to Gmail SMTP server
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(SENDER_EMAIL, APP_PASSWORD)

        # Send email to each recipient
        for recipient in recipient_emails:
            msg = MIMEMultipart()
            msg["From"] = SENDER_EMAIL
            msg["To"] = recipient
            msg["Subject"] = subject

            msg.attach(MIMEText(message_body, "plain"))

            server.sendmail(SENDER_EMAIL, recipient, msg.as_string())
            print(f"Email sent successfully to {recipient}")

        server.quit()
        print("\nAll emails sent successfully!")

    except Exception as e:
        print("Error occurred:", e)

if __name__ == "__main__":
    send_email()