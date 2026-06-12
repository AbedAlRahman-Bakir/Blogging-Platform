import regex

def is_strong_password(password: str) -> bool:
    ''' Check if the password is 8+ characters long'''
    if (len(password) >= 8):
        return True
    return False

def is_valid_email(email: str) -> bool:
    """ Check if the email is valid"""
    email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(regex.match(email_regex, email))

def is_valid_username(username: str) -> bool:
    """ Check if the username is valid"""
    username_regex = r'^[a-zA-Z0-9_]{3,30}$'
    return bool(regex.match(username_regex, username))

def match_passwords(password: str, confirm_password: str) -> bool:
    """ Check if the passwords match"""
    return password == confirm_password
