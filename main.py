import sys
from datetime import date

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from config import get_config
from content_generator import generate_content
from email_sender import send_email


def main():
    cfg = get_config()

    print("Generating content via DeepSeek...")
    body = generate_content(cfg["deepseek_api_key"])
    print(f"Content generated ({len(body)} chars)")

    today = date.today().strftime("%Y-%m-%d")
    subject = f"每日邮件 - {today}"

    print(f"Sending email to {cfg['receiver_email']}...")
    send_email(
        sender=cfg["qq_email"],
        auth_code=cfg["qq_auth_code"],
        receiver=cfg["receiver_email"],
        subject=subject,
        body=body,
    )
    print("Email sent successfully!")


if __name__ == "__main__":
    main()
