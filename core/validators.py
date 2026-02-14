
import re

RE_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
RE_PHONE = re.compile(r"^[\d\s\+\-\(\)]{5,20}$")

def normalize_phone(phone):
    return re.sub(r"[^\d]", "", phone)


def validate_email(email):
    return bool(RE_EMAIL.match(email)) if email else True

def validate_phone(phone):
    return bool(RE_PHONE.match(phone)) if phone else True