# Dictionary storing user credentials and their roles
users = {
    "alice": {"password": "1234", "role": "admin"},
    "bob": {"password": "abcd", "role": "user"},
}

# Permissions assigned to each role
permissions = {
    "admin": ["read", "write", "delete"],  # Admins can read, write, and delete
    "user": ["read"]                       # Regular users can only read
}

def login(username, password):
    """
    Check if the username exists and the password matches.
    Returns the user's role if login is successful, otherwise returns None.
    """
    if username in users and users[username]["password"] == password:
        return users[username]["role"]
    return None

def check_access(role, action):
    """
    Check if a role has permission to perform a certain action.
    Returns True if allowed, False otherwise.
    """
    return action in permissions.get(role, [])

# Simulate a user login and permission check
role = login("alice", "abcd")  # Attempt to login as 'bob'

if role:
    action = "delete"  # Action user tries to perform
    if check_access(role, action):
        print(f"Access granted for {action}")
    else:
        print(f"Access denied for {action}")
else:
    print("Invalid login")
