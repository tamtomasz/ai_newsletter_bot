import os

from dotenv import load_dotenv
from simplegmail import Gmail


load_dotenv()


def get_gmail_client():
    """
    Returns an authenticated Gmail client using paths from environment variables.
    """
    creds_path = os.environ.get("GOOGLE_CLIENT_SECRET_PATH")
    token_path = os.environ.get("TOKEN_PATH")

    if not creds_path or not os.path.exists(creds_path):
        raise RuntimeError(
            "GOOGLE_CLIENT_SECRET_PATH is not set or file does not exist"
        )

    gmail = Gmail(client_secret_file=creds_path, creds_file=token_path)
    return gmail
