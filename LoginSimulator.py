def login():
    stored_username = "official"
    stored_password = "sirjani"

    print("--- Welcome to the System ---")
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == stored_username and password == stored_password:
        print("Access Granted!")
    else:
        print("Access Denied. Invalid credentials.")

login()
