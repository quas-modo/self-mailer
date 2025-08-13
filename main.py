import argparse
from construct_email import send_email, get_empty_html, get_remind_html

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="send yourself email monthly.")
    parser.add_argument("--smtp_server", type=str, help="SMTP server")
    parser.add_argument("--smtp_port", type=int, help="SMTP port")
    parser.add_argument("--sender", type=str, help="Sender email address")
    parser.add_argument("--receiver", type=str, help="Receiver email address")
    parser.add_argument("--sender_password", type=str, help="Sender email password")

    args = parser.parse_args()
    html = get_remind_html()
    send_email(args.sender, args.receiver, args.sender_password, args.smtp_server, args.smtp_port, html)

    