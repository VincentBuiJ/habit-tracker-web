

def check_password_level(password):
    is_upper = False
    eight_or_more_chars = False
    has_numeric = False

    if len(password) >= 8:
        eight_or_more_chars = True
    for char in password:
        if char.isupper():
            is_upper = True
        if char.isnumeric():
            has_numeric = True

    if eight_or_more_chars and has_numeric and is_upper:
        return f"{password}: Strong!"
    else:
        return f"{password}: Weak!"


password1 = "F234dFfafeaf"
password2 = "cool"
password3 = "sdfrefeS"

password_list = [password1, password2, password3]
for password in password_list:
    print(check_password_level(password))

    