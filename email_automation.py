import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

def send_email(sender_email, sender_password, recipient_email, subject, body, attachment_path=None):
    try:
        # Create the email
        message = MIMEMultipart()
        message['From'] = sender_email
        message['To'] = recipient_email
        message['Subject'] = subject

        # Attach the email body
        message.attach(MIMEText(body, 'plain'))

        
        if attachment_path:
            with open(attachment_path, 'rb') as attachment:
                mime_base = MIMEBase('application', 'octet-stream')
                mime_base.set_payload(attachment.read())
                encoders.encode_base64(mime_base)
                mime_base.add_header('Content-Disposition', f'attachment; filename={attachment_path.split("/")[-1]}')
                message.attach(mime_base)

    
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.send_message(message)

        print("Email sent successfully!")

    except Exception as e:
        print(f"Failed to send email: {e}")


if __name__ == "__main__":
    
    sender_email = "your_email@gmail.com"
    sender_password = "your_password"  

   
    recipient_email = "recipient_email@gmail.com"
    subject = "Automated Email"
    body = "Hello, this is an automated email sent using Python."
    attachment_path = None  # Example: "path/to/your/attachment.txt"

    send_email(sender_email, sender_password, recipient_email, subject, body, attachment_path)
