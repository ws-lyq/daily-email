import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


SMTP_HOST = "smtp.qq.com"
SMTP_PORT = 465


def send_email(
    sender: str, auth_code: str, receiver: str, subject: str, body: str
) -> None:
    msg = MIMEMultipart("alternative")
    msg["From"] = sender
    msg["To"] = receiver
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain", "utf-8"))
    msg.attach(MIMEText(body.replace("\n", "<br>"), "html", "utf-8"))

    with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT) as server:
        server.login(sender, auth_code)
        server.sendmail(sender, [receiver], msg.as_string())
