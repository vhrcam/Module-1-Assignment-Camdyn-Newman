# Simple Login Demonstration
users = {
    "admin00": "admin",
    "user1": "user"
}

def login(username):
    if username in users:
        role = users[username]
        print(f"Login successful! You are logged in as: {role}")
        return role
    else:
        print("Login failed. User not found.")
        return None

def admin_action(role):
    if role == "admin":
        print("Admin access granted.")
    else:
        print("Admin access denied.")

def user_action(role):
    if role == "user":
        print("User access granted.")
    else:
        print("User access denied.")

def main():
    print("== My Login System ==")
    
    username = input("Enter username (admin00 / user1): ")
    
    role = login(username)
    
    if role:
        print("\nChoose an action:")
        print("1. Admin action")
        print("2. User action")
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            admin_action(role)
        elif choice == "2":
            user_action(role)
        else:
            print("Invalid option selected.")

if __name__ == "__main__":
    main()
