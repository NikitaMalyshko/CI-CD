from validator import validate_email, validate_password

def test_valid_emails():
    assert validate_email("test@example.com") == True
    assert validate_email("user.name@domain.co") == True
    assert validate_email("user@sub.domain.com") == True

def test_invalid_emails():
    assert validate_email("plaintext") == False
    assert validate_email("@domain.com") == False
    assert validate_email("user@.com") == False
    assert validate_email("user@domain") == False

def test_valid_passwords():
    assert validate_password("Abcdef1g") == True
    assert validate_password("StrongPass1") == True

def test_invalid_passwords():
    assert validate_password("short1") == False       # короткий
    assert validate_password("nouppercase1") == False # нет заглавной
    assert validate_password("NOLOWERCASE1") == False # нет строчной
    assert validate_password("NoDigitsHere") == False # нет цифры