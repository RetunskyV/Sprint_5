import random
import string


def generate_email():
    prefix = ''.join(random.choices(string.ascii_lowercase, k=8))
    return f"{prefix}@test.com"