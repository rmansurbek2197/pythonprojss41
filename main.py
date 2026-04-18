import hashlib
import getpass

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def create_account():
    username = input("Ismingizni kiriting: ")
    password = getpass.getpass("Parolni kiriting: ")
    hashed_password = hash_password(password)
    return username, hashed_password

def login_account():
    username = input("Ismingizni kiriting: ")
    password = getpass.getpass("Parolni kiriting: ")
    return username, password

def check_credentials(username, password):
    stored_username, stored_hashed_password = stored_credentials.get(username)
    if stored_username and stored_hashed_password == hash_password(password):
        return True
    return False

stored_credentials = {}

def main():
    while True:
        print("1. Akkunt qilish")
        print("2. Tizimga kirish")
        print("3. Chiqish")
        choice = input("Tanlang: ")
        if choice == "1":
            username, hashed_password = create_account()
            stored_credentials[username] = (username, hashed_password)
            print("Akkount qilingan")
        elif choice == "2":
            username, password = login_account()
            if check_credentials(username, password):
                print("Tizimga kirdingiz")
            else:
                print("Nog'tek qurilma")
        elif choice == "3":
            break
        else:
            print("Nog'tek buyruq")

main()