login_test_date = [
    ("john", "demo", True, None),
    ("wronguser", "wrongpwd", False, "The username and password could not be verified."),
    ("john", "wrongpwd", False, "The username and password could not be verified."),
    ("","", False, "Please enter a username and password."),
]