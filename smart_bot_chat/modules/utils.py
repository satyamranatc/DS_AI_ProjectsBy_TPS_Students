import secrets

def generate_session_secret():
    return secrets.token_hex(16)

def format_response(response_text):
    return response_text.capitalize()
