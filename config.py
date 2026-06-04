import os


def get_config():
    return {
        "qq_email": os.environ["QQ_EMAIL"],
        "qq_auth_code": os.environ["QQ_AUTH_CODE"],
        "deepseek_api_key": os.environ["DEEPSEEK_API_KEY"],
        "receiver_email": os.environ.get("RECEIVER_EMAIL") or os.environ["QQ_EMAIL"],
    }
